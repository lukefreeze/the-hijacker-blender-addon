# The mixing desk

[← Back to the docs index](README.md)

The mixing desk is the main window of The Hijacker. It has one channel strip for each channel in the Video Sequence Editor (VSE). The strip for VSE channel 1 is **CH 1**, and so on. Nine strips make a **group**, and more groups appear to the right as you use higher channels (up to 32 channels).

![The mixing desk with nine channel strips and the master section](images/desk-overview.png)

To open it, switch an area to the Node Editor and click **The Hijacker** in that area's header. Click it again to close the desk and give audio back to Blender.

## One channel strip

Every strip has the same controls, from top to bottom:

![One channel strip with numbered controls](images/desk-channel-strip.png)

*Control 1, the **CH n** label, sits above the strip (see the overview above), so it has no number in this picture.*

| # | Control | What it does |
|---|---------|--------------|
| 1 | **CH n** label | Shows which VSE channel the strip controls. |
| 2 | **M** (mute) | Silences the channel. Click again to un-mute. It also mutes the strips in the VSE. |
| 3 | **S** (solo) | Plays only this channel (and any other soloed channels). Click again to clear. |
| 4 | **Gain** knob | A trim control that sits before the fader and the racks. Range is about -12 dB to +12 dB (0.25x to 4x). Use it to bring a quiet recording up to a sensible level before the effects hear it. Drag the knob up or down. |
| 5 | **SENDS** | One slot for each effect rack on the desk (always at least three slots). The label is the rack type and its number: **NG** noise gate, **CMP** compressor, **MBC** multiband compressor, **EQ**, **R** reverb, **D** delay. For example, `EQ - 2` is rack number 2, an EQ. A lit slot means this channel is sent through that rack. Click a slot to switch it on or off. It does the same thing as the channel buttons on the rack itself. |
| 6 | **HIGH** knob | Quick tone control: high shelf at 8 kHz, plus or minus 24 dB. |
| 7 | **MID** knob | Mid band: peak at 1 kHz, plus or minus 24 dB. |
| 8 | **LOW** knob | Low shelf at 200 Hz, plus or minus 24 dB. |
| 9 | **PAN** knob | Left to right position. Double-click to snap back to the centre. |
| 10 | **Fader** | The channel volume. Drag the handle up or down. The range is silence at the bottom to about +1.9 dB at the top. The line near the middle of the rail marks unity (0 dB). Double-click the handle to return to unity. |
| 11 | **Level meter** | The thin meter beside the fader. It shows the peak level of the channel after the racks, using the same dB scale as the master meter. |
| 12 | **Value box** (`CH 1 PK +1.9 db`) | Shows the fader level in dB. Click it to type an exact value (as a number from 0.001 to 1.25, where **1** is unity). Double-click it to return to unity. |

The HIGH, MID and LOW knobs are a simple three-band tone control. For detailed EQ work, use the [Parametric EQ rack](racks/eq.md).

## Moving around the desk

| Action | How |
|--------|-----|
| Scroll up and down | Mouse wheel |
| Scroll left and right | **Shift** + mouse wheel |
| Pan | Hold the **middle mouse button** and drag, or use a two-finger trackpad swipe |
| Zoom | Pinch on a trackpad, or **Ctrl** + middle mouse button |
| Back to the start position | **Home** |
| Open the audio settings | Click the speaker button at the right of the Node Editor header ([audio settings](audio-settings.md)) |

The desk remembers its zoom and position in the .blend file. Right-click is switched off on the desk so Blender's own menu doesn't pop up by accident.

## Undo

Fader moves, knob changes, mute and solo, and rack changes are added to Blender's undo history, so **Ctrl+Z** works as usual.

## Related pages

- [The master section and meter](master-meter.md)
- [Rack basics: adding, assigning and ordering racks](racks.md)
- [Audio settings](audio-settings.md)
