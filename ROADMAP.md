# The Hijacker — Development Roadmap

---

## STATUS: v1.0.2 released

Version 1.0.2 is out. Everything is working on Windows and macOS (Apple Silicon). On Linux the engine and mixing desk work, but the AI racks are untested. What's still open is listed under "Still to do" and "Future" below.

---

## COMPLETED ✅

### Core Engine
- [x] Custom C++ audio engine (`hijacker_engine`) — PortAudio real-time playback
- [x] pybind11 Python bindings — full engine control from Blender
- [x] Native builds for Windows, macOS (Apple Silicon) and Linux, for both Blender 4.x (Python 3.11) and 5.x (Python 3.13)
- [x] Cross-platform GitHub Actions CI — engine builds and engine tests on Windows / macOS / Linux
- [x] WAV reader — 16/24/32-bit PCM and IEEE float, multi-channel
- [x] True atomic multi-channel sync — all channels start from the exact same sample
- [x] Static PortAudio linking on macOS — no Homebrew needed

### Mixing Desk
- [x] 9-channel GPU-drawn HUD in Blender's Node Editor
- [x] Per-channel fader with dB readout (linear multiplier → dB conversion)
- [x] Gain knob, three-band EQ, stereo pan, mute, solo
- [x] Real-time peak meters on a dB scale (19-segment LED style) with peak hold, matching the master meter
- [x] Master section with loudness readouts (LUFS and true peak)
- [x] Send slots — per-channel rack assignment
- [x] Scrollable, scalable HUD — zoom and pan with mouse
- [x] PNG skin system — full visual reskinning via `skins/default/`, plus the PACK-A-PUNCH skin mode
- [x] Final PNG skins for every rack (expanded and collapsed), the add-rack buttons and the table background
- [x] Undo support (`bpy.ops.ed.undo_push` after edits) and the file is marked as changed after edits

### DSP Racks
- [x] Single-band compressor
- [x] 4-band multiband compressor
- [x] 7-band parametric EQ
- [x] Freeverb reverb
- [x] Noise gate (downward expander)
- [x] Stereo delay with ping-pong and LP filter
- [x] Presets (◄ ► arrows) on the compressors, EQ, reverb, gate and delay
- [x] Rack reordering, per-rack channel assignment and bypass
- [x] Removing or reordering a rack takes effect instantly, even during playback

### Booster
- [x] Boost up to +40 dB, beyond Blender's strip volume limit
- [x] Look-ahead limiter on the linked channels, or limiter off for deliberate distortion
- [x] Strip volume (static or keyframed) is baked into the boosted copy
- [x] Float WAV output, with the extra gain carried on the new strip's volume

### Mixdown Rack
- [x] Mix mode — all channels summed to one stereo file
- [x] Bake mode — each channel rendered individually, effects baked in
- [x] WAV 16/24/32-bit float, FLAC format support
- [x] 44.1 / 48 / 96kHz sample rate options
- [x] Custom timeline range
- [x] Auto-versioned output filenames
- [x] Background rendering — Blender stays responsive
- [x] Import modes — mute the originals, keep them active, or remove them after the render

### AI Racks (5 racks)
- [x] VoiceFixer — voice restoration (repairs degraded/clipped audio), three restoration modes
- [x] Demucs — stem separation, four models including a six-stem model (adds piano and guitar)
- [x] kNN-VC — voice conversion, with a reference-voice list and a quick preview
- [x] Piper TTS — offline neural text-to-speech, with an in-add-on voice browser and downloader (voices come from the official piper-voices repository on Hugging Face)
- [x] Whisper — speech-to-text and subtitles, with a model-size selector (tiny to large-v3), transcribe or translate, and SRT export
- [x] Each AI rack installs its own engine and models on first use, with a live progress bar and resume
- [x] Runs in the background, so Blender stays usable

> Note: DeepFilterNet was built but retired — VoiceFixer produces significantly better results for voice restoration.

### Distribution and packaging
- [x] Universal add-on zip: one zip with all platform binaries, the right one picked at load time
- [x] `__init__.py` for Blender add-on registration
- [x] macOS Apple Silicon native build; Piper on macOS runs under Rosetta

### Platform testing
- [x] Windows: Blender 4.5, 5.2 and 5.3, including the AI racks
- [x] macOS (Apple Silicon): Blender 4.5 and 5.1, including the AI racks

### Bug fixes
- [x] Forward seek during playback (frame delta threshold)
- [x] VU meter stale reference fix
- [x] Fader visual bottom pad with correct drag tracking
- [x] Send slot layout — rack positioning stable with 4+ racks
- [x] Mixer desk background anchored (no stretch on slot expansion)

---

## STILL TO DO 📋

- [ ] Linux real-world testing of the AI racks (the engine and desk already work)
- [ ] Re-process handling: replace the previous output strip cleanly when an AI rack is run a second time (at the moment each run adds a new strip)
- [ ] GitHub Actions release job: build and attach the zip when a version tag is pushed (the zip is currently built by a script and uploaded by hand)
- [ ] Whole-rack-chain presets

---

## FUTURE (Post v1.0) 🔮

### New DSP racks
- [ ] **Denoise rack (targeted for 1.1)** — removes steady background hiss and fuzz from voice, including the noise that sits underneath the words (the Gate rack only mutes the gaps between them). Spectral gating: a **Learn Noise** button samples the quiet part of the selected strip (or a chosen region) as the noise profile, then **Reduction** and **Sensitivity** knobs set how hard it works, with light smoothing in time and frequency so it doesn't leave "musical noise" artefacts. It would be written inside the C++ engine rather than using SciPy (which Blender doesn't ship), so it works in the Mixdown render with no new Python dependencies. The first version can be offline-only (applied at mixdown), because the FFT adds a small delay; live monitoring can follow. Proven by hand on the promo voice-over: about 6 dB less hiss in the gaps with the speech level unchanged. A later option is a neural denoiser (such as RNNoise, BSD licensed) for noise that changes over time, which would mean bundling a model.
- [ ] De-esser — tame harsh sibilance on dialogue
- [ ] Harmonic exciter — adds studio warmth and presence
- [ ] Mid/Side processor

### AI racks
- [ ] Optional SCNet model for the Demucs rack. Demucs's pretrained weights are published for research use only (see [Models and responsible use](README.md#models-and-responsible-use)), which limits commercial use of that rack. [SCNet](https://github.com/starrytong/SCNet) is a comparable stem separator whose author has stated in writing that the released weights are MIT licensed ([issue #35](https://github.com/starrytong/SCNet/issues/35)). Both are trained on MUSDB18-HQ, so the dataset question isn't fully settled for either, but an explicit grant is a better starting point. If you fork this and need commercial use, this is the place to start: it needs a new runner and install path alongside `ai_engines/demucs/`.

### Distribution
- [ ] General in-add-on model browser — find and download AI models from Hugging Face for any rack (Piper voices and Whisper sizes already have their own pickers)

### Platform
- [ ] Linux AI engines: confirm Piper and the Python-based AI racks work, and build or fetch anything that's missing (macOS is done)

---

## PRIORITY ORDER

1. ✅ **Rack skins**
2. ✅ **Mixdown rack**
3. ✅ **Universal zip packaging**: one zip, all platforms
4. ✅ **Windows and macOS testing**
5. ✅ **Undo and save trigger**
6. 🔧 **Linux AI rack testing, re-process handling, release job**: next up
7. 🔮 **Denoise rack**: 1.1
8. 🔮 **De-esser and exciter**: after 1.0
9. 🔮 **General model browser**: after 1.0
10. 🔮 **Optional SCNet model for the Demucs rack**: after 1.0, or as a fork starting point
