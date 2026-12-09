# The Booster

[← Back to the docs index](../README.md) · [Rack basics](../racks.md)

Blender's strip volume can't go past a certain level. The Booster raises a very quiet clip by up to **+40 dB**, far beyond that limit. It is a one-click tool, not a live effect. It makes a new, louder copy of the clip on your timeline.

![The Booster rack](../images/rack-booster.png)

## Controls

| # | Control | What it does |
|---|---------|--------------|
| 1 | **BOOST** knob | The amount of gain, from 0 to +40 dB. The value is printed under the knob (for example `+6.0 dB`). |
| 2 | **IN meter** | Shows the level of the clip going in. |
| 3 | **OUT (est.) meter** | Shows an estimate of the level coming out after the boost. Check it stays out of the red. |
| 4 | **Quick-set buttons** (+6, +12, +18, +24, +30, +40) | Jump straight to that boost. The selected one is highlighted. |
| 5 | **APPLY BOOST** | Makes the boosted copy of the clip. |
| 6 | **LIMIT: ON / OFF** | Chooses what happens to loud peaks. **LIMIT: ON** smoothly turns peaks down so you can boost a lot without distortion. **LIMIT: OFF** lets the signal go past full scale, which gives distortion on purpose. |
| 7 | **Output ch** (`-  auto  +`) | Which channel the boosted copy goes on. **auto** picks the next free channel. Use **-** and **+** to pick a particular one. The small line under it lists the channels that are free. |
| 8 | **Status text** | Shows **READY**, or the progress while it is working. |

The channel buttons at the top right choose which channel is boosted. The preset arrows step through six presets: **+6 dB**, **+12 dB**, **+18 dB**, **+24 dB**, **+6 Raw** and **+12 Raw**. The **Raw** presets have the limiter off. See also [Rack basics](../racks.md#the-rack-header).

## How to use it

1. Add the **Booster** rack and switch on the channel that holds the quiet clip.
2. Set the boost with the knob or a quick-set button.
3. Choose **LIMIT: ON** for a clean result, or **LIMIT: OFF** for a distorted one.
4. Click **APPLY BOOST**. The boosted copy appears as a new strip on the output channel, and the original is muted so you can compare the two.

With the limiter off, the boosted file is saved at full scale and the extra gain sits on the new strip's volume. It sounds the same, and the timeline waveform shows the boost.

## Tips

- Boost in steps. A quiet phone recording often needs +18 to +24 dB.
- If you hear hiss rising along with the voice, run the boosted clip through a [Noise Gate](noise-gate.md) or [VoiceFixer](../ai-racks/voicefixer.md).

[← Back to the docs index](../README.md)
