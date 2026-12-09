# The master section and meter

[← Back to the docs index](README.md)

The master section is a single panel pinned to the right-hand edge of the desk. It always stays in the same place and the same size, however far you scroll or zoom the desk. There is only ever one master, even when you have several groups of nine channels.

Everything you hear passes through it, after every channel and rack.

![The master section during playback](images/master-meter.png)

## Controls

| # | Control | What it does |
|---|---------|--------------|
| 1 | **Collapse arrow** (`>`) | Folds the panel into a thin tab on the edge of the desk, so it is out of the way of the racks. Click the tab to bring the panel back. Your choice is saved in the .blend file. |
| 2 | **CLIP light** | Flashes red while the master output is hitting 0 dBFS (digital full scale). It goes out by itself once the signal drops below that, so it is not a latch. If it flashes, lower the master fader or the loudest channels. |
| 3 | **Fader** | The master volume. Drag the handle, or click anywhere on the track to jump there. The range is silence at the bottom to +6 dB at the top. It has a small notch at 0 dB. Double-click to return to 0 dB. |
| 4 | **Level meter** | A bar showing the loudness of the master output over a scale of +6, 0, -6, -12, -24 and -48 dB. The bar is green for safe levels, yellow, then orange as you get close to 0 dB, and red above it. A thin tick holds the highest recent peak for about a second and a half before it falls. |
| 5 | **Loudness readouts** | Five numbers measured to the international broadcast standard (EBU R128 / ITU-R BS.1770). See the table below. Click the readout block to start a fresh measurement. The measurement also restarts every time you press Play. |
| 6 | **dB readout** (`+0.0 dB`) | The current master fader level. Double-click it to return to 0 dB. |

![The master section collapsed into a tab](images/master-collapsed.png)

*The collapsed master. The clip light still shows on the tab.*

## What the loudness numbers mean

| Reading | Meaning | Useful for |
|---------|---------|------------|
| **M** (momentary) | Loudness over the last 0.4 seconds, in LUFS. | Seeing the loudness jump around as you play. |
| **S** (short-term) | Loudness over the last 3 seconds, in LUFS. | A steadier view of how loud a passage is. |
| **I** (integrated) | Average loudness since the measurement started, in LUFS. | The number most platforms care about. Streaming and video sites normally aim for about -14 to -16 LUFS. |
| **LRA** | Loudness range, in LU. How much the loudness changes between quiet and loud sections. | Checking dialogue isn't jumping between whispers and shouts. |
| **TP** (true peak) | The highest peak, in dBTP, including peaks between samples. | Keeping under -1 dBTP to avoid clipping on export or on streaming sites. |

A reading shows `--` until there is something to measure. The numbers fill in while the timeline plays.

## Tips

- Set the loudness by playing the whole project once, then reading **I** at the end. If it's too quiet or loud, change the master fader and play again.
- The master section works on live playback. To get your effects and levels into a video file, use the [Mixdown rack](racks/mixdown.md).

[← Back to the docs index](README.md)
