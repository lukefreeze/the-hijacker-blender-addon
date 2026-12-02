# =============================================================================
# core/meters.py
# VU meter timer and peak-hold ballistics.
#
# Meter levels come directly from the C++ engine (get_meter_rms / get_meter_peak)
# which are updated every audio callback (~10ms). No envelope pre-building needed.
# =============================================================================

import math
import time

import bpy

from core.constants import (
    MAX_CHANNELS, DEFAULT_CHANNELS, METER_POLL_INTERVAL,
    METER_DECAY, PEAK_HOLD_TIME,
)
from core.engine import get_engine
from core import vse_compat as _vse
from core import perf_monitor as _perf_mod


# Module-level meter state (read by ui/mixer/mixer_hud.py for drawing)
_engine_levels          = [0.0] * MAX_CHANNELS
_peak_hold              = [0.0] * MAX_CHANNELS
_peak_hold_timer        = [0.0] * MAX_CHANNELS
_meter_timer_registered = False
_redraw_counter         = 0   # throttle redraws to every other tick (10fps)

# What the desk's channel meters actually draw: PEAK level on a dB scale, the same
# law as the master meter (-60 dB at the bottom, +6 dB at the top, 0 dBFS at ~91%).
# The linear RMS arrays above are kept for other readers (the Booster rack); RMS
# of real music sits 10-15 dB below its peaks, so drawn on a linear scale it made
# every channel look far quieter than the master meter. Values are 0..1 bar fractions.
_disp_levels            = [0.0] * MAX_CHANNELS
_disp_peak              = [0.0] * MAX_CHANNELS
_bar_lin                = [0.0] * MAX_CHANNELS   # linear peak with fall ballistics
_hold_lin               = [0.0] * MAX_CHANNELS   # linear peak-hold tick
_hold_age               = [0.0] * MAX_CHANNELS
_last_poll_t            = None


def _lin_to_p(v):
    """Linear amplitude -> meter bar fraction on the master meter's dB scale."""
    from core import master as _mc
    if v <= 1e-4:
        return 0.0
    db = 20.0 * math.log10(v)
    return max(0.0, min(1.0, (db - _mc.DB_MIN) / (_mc.DB_MAX - _mc.DB_MIN)))


# ---------------------------------------------------------------------------
# Meter timer
# Runs independently so meters animate even without mouse movement.
# Reads directly from the C++ engine — accurate for any file length,
# no truncation issues, no memory overhead.
# ---------------------------------------------------------------------------
def _meter_timer():
    global _engine_levels, _peak_hold, _peak_hold_timer

    from ui.mixer.mixer_hud import pb_ui_enabled
    if not pb_ui_enabled:
        _engine_levels = [0.0] * MAX_CHANNELS
        for _i in range(MAX_CHANNELS):
            _disp_levels[_i] = _disp_peak[_i] = _bar_lin[_i] = _hold_lin[_i] = 0.0
        return METER_POLL_INTERVAL

    # Sustained-slow-redraw check — see core/perf_monitor.py. Cheap (just
    # compares a couple of numbers most ticks), so it's fine to run on
    # every meter-timer tick rather than needing its own timer.
    _perf_mod.check_and_maybe_warn()

    try:
        scene = bpy.context.scene
        if not scene or not scene.sequence_editor:
            return METER_POLL_INTERVAL

        fps    = scene.render.fps / scene.render.fps_base
        tracks = getattr(scene, "pb_sync_tracks", [])
        is_playing = bool(bpy.context.screen and
                          bpy.context.screen.is_animation_playing)
        current_frame = scene.frame_current

        # Auto-detect new channels — round up to next multiple of 9.
        # Only call sync once per detection — if len(tracks) still doesn't
        # match after sync, wait for next timer tick rather than looping.
        if scene.sequence_editor:
            highest = max((s.channel for s in _vse.get_all_strips(scene.sequence_editor)
                           if s.type == "SOUND" and s.sound), default=0)
            needed  = max(DEFAULT_CHANNELS, ((highest + 8) // 9) * 9)
            if needed > len(tracks):
                from ui.mixer.interaction import _sync_tracks_to_vse
                _sync_tracks_to_vse(scene, reset_values=False)
                tracks = getattr(scene, "pb_sync_tracks", [])
                for area in bpy.context.screen.areas:
                    area.tag_redraw()

        # Read live meter levels from C++ engine
        engine = get_engine()
        hj     = engine.get_engine() if engine else None

        new_rms  = [0.0] * MAX_CHANNELS
        new_peak = [0.0] * MAX_CHANNELS

        if hj:
            for i in range(MAX_CHANNELS):
                new_rms[i]  = hj.get_meter_rms(i)
                new_peak[i] = hj.get_meter_peak(i)
        else:
            if not hasattr(_meter_timer, '_no_hj_warned'):
                _meter_timer._no_hj_warned = True
                print("[METER] WARNING: hj is None — engine not available, meters will be 0")

        # Master bus meter (peak + clip latch) — see core/master.py
        try:
            from core import master as _master
            _master.poll(hj)
        except Exception:
            pass

        # Update EngineState.current_frame for rack waveform display.
        # No cursor driving — Blender's cursor stays under its own control.
        if hj and is_playing:
            try:
                st = hj.get_state()
                if st:
                    fps_r = scene.render.fps / scene.render.fps_base
                    st.current_frame = int(hj.get_playhead_s() * fps_r)
            except Exception:
                pass

        # Feed the shared waveform ring buffer — used by noise gate and
        # deepfilternet racks. Populated here so the buffer fills during
        # playback regardless of which racks are currently visible.
        if is_playing and hj:
            try:
                import collections as _coll
                from ui.racks.rack_noisegate import (
                    _NG_RMS_HISTORY, _NG_HISTORY_LEN)
                for i in range(MAX_CHANNELS):
                    if new_rms[i] > 0.0 or i in _NG_RMS_HISTORY:
                        if i not in _NG_RMS_HISTORY:
                            _NG_RMS_HISTORY[i] = _coll.deque(
                                maxlen=_NG_HISTORY_LEN)
                        _NG_RMS_HISTORY[i].append((current_frame, new_rms[i]))
            except Exception:
                pass

        # PACK-A-PUNCH transition: while its audio cue plays, the desk meters
        # show the music (a spectrum across the 9 channels) instead of the
        # channels' own signal — see core/packapunch.py audio_meter_levels().
        # It returns None the moment the cue ends, so on the next tick the
        # meters are driven by their channels again and the normal
        # ballistics below ease the bars down. Muted channels are not
        # zeroed during this — the meters are a visual here, not a signal.
        _pap_levels = None
        try:
            from core import packapunch as _pap_m
            _pap_levels = _pap_m.audio_meter_levels()
        except Exception:
            pass
        if _pap_levels is not None:
            _lv_r, _lv_p = _pap_levels
            _nb = len(_lv_r)
            for i in range(MAX_CHANNELS):
                new_rms[i]  = _lv_r[i % _nb]
                new_peak[i] = _lv_p[i % _nb]
        else:
            # Zero out muted channels
            for i in range(MAX_CHANNELS):
                if i < len(tracks) and tracks[i].mute:
                    new_rms[i] = new_peak[i] = 0.0

        # Apply ballistics
        decay = METER_DECAY * (2.0 if is_playing else 0.5)

        for i in range(MAX_CHANNELS):
            rms  = min(new_rms[i],  1.0)
            peak = min(new_peak[i], 1.0)

            # Peak-hold dot
            if peak >= _peak_hold[i]:
                _peak_hold[i]       = peak
                _peak_hold_timer[i] = 0.0
            else:
                _peak_hold_timer[i] += METER_POLL_INTERVAL
                if _peak_hold_timer[i] > PEAK_HOLD_TIME:
                    _peak_hold[i] = max(0.0, _peak_hold[i] - decay)

            # Bar — instant attack, smooth decay
            _engine_levels[i] = (rms if rms > _engine_levels[i]
                                  else max(0.0, _engine_levels[i] - decay))

        # dB-scaled display levels (same peak + dB law and fall rates as the master meter)
        global _last_poll_t
        from core import master as _mc
        _now = time.perf_counter()
        _dt = (METER_POLL_INTERVAL if _last_poll_t is None
               else max(0.0, min(0.5, _now - _last_poll_t)))
        _last_poll_t = _now
        for i in range(MAX_CHANNELS):
            if _pap_levels is not None:
                # PACK-A-PUNCH music cue: its levels are already a 0..1 visual
                _disp_levels[i] = _engine_levels[i]
                _disp_peak[i]   = _peak_hold[i]
                _bar_lin[i] = _hold_lin[i] = _hold_age[i] = 0.0
                continue
            pk = new_peak[i]
            if pk >= _bar_lin[i]:
                _bar_lin[i] = pk
            else:
                _bar_lin[i] *= 10.0 ** (-_mc.FALL_DB_PER_S * _dt / 20.0)
                if _bar_lin[i] < 1e-4:
                    _bar_lin[i] = 0.0
            if pk >= _hold_lin[i]:
                _hold_lin[i] = pk
                _hold_age[i] = 0.0
            else:
                _hold_age[i] += _dt
                if _hold_age[i] > PEAK_HOLD_TIME:
                    _hold_lin[i] *= 10.0 ** (-_mc.HOLD_FALL_DB_PER_S * _dt / 20.0)
                    if _hold_lin[i] < 1e-4:
                        _hold_lin[i] = 0.0
            _disp_levels[i] = _lin_to_p(_bar_lin[i])
            _disp_peak[i]   = _lin_to_p(_hold_lin[i])

        # Read GR levels from C++ engine for rack display
        if hj:
            try:
                s = hj.get_state()
                try:
                    from Racks import _gr_levels, get_rack_channels
                    racks = getattr(scene, "pb_racks", []) if scene else []
                    for ri, rack in enumerate(racks):
                        if not rack.enabled: continue
                        assigned = get_rack_channels(rack)
                        for ch in assigned:
                            if ch < 0 or ch >= MAX_CHANNELS: continue
                            try:
                                gr_vals = s.get_gr_levels(ch)
                                if rack.effect_type == "COMP_SINGLE":
                                    _gr_levels.setdefault(ri, {})[ch] = (
                                        gr_vals[0] / 24.0 if gr_vals else 0.0)
                                elif rack.effect_type == "COMP_MULTI":
                                    _gr_levels.setdefault(ri, {})[ch] = (
                                        max(gr_vals) / 24.0 if gr_vals else 0.0)
                            except Exception:
                                pass
                except Exception:
                    pass
            except Exception:
                pass

        # Update rack LED states
        try:
            from Racks import update_led_states
            update_led_states(is_playing)
        except Exception:
            pass

    except Exception as e:
        print(f"[METER] timer error: {e}")

    # Throttled HUD redraw — every other tick (10fps) to halve GPU draw load.
    # PackAPunch is the exception: its racks play looping screen animations at
    # 12fps, and a 10fps redraw can't show 12 frames a second — frames get
    # skipped unevenly, which reads as a speed that keeps changing (the
    # animation only looks right while something else, like playback or mouse
    # movement, is forcing extra redraws). So that skin redraws every tick (20fps).
    global _redraw_counter
    _redraw_counter += 1
    _full_rate = False
    try:
        from ui.mixer.texture_cache import get_active_skin as _gas_meter
        _full_rate = _gas_meter() == "packapunch"
    except Exception:
        pass
    if _full_rate or _redraw_counter >= 2:
        _redraw_counter = 0
        try:
            for window in bpy.context.window_manager.windows:
                for area in window.screen.areas:
                    if area.type == "NODE_EDITOR":
                        area.tag_redraw()
        except Exception:
            pass

    return METER_POLL_INTERVAL


def _ensure_meter_timer():
    global _meter_timer_registered
    if not _meter_timer_registered:
        bpy.app.timers.register(_meter_timer, first_interval=METER_POLL_INTERVAL)
        _meter_timer_registered = True
        print("[METER] timer registered")


def _cancel_meter_timer():
    global _meter_timer_registered
    if _meter_timer_registered:
        try:
            bpy.app.timers.unregister(_meter_timer)
        except Exception:
            pass
        _meter_timer_registered = False

# ---------------------------------------------------------------------------
# Legacy stubs — kept so Loader.py and audio.py imports don't break.
# Envelope building is no longer used; meters read from the C++ engine.
# ---------------------------------------------------------------------------
_envelope_cache = {}

def get_envelope(filepath, fps):
    return [], []

def prebuild_envelopes():
    pass
