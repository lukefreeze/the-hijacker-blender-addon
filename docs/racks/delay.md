# Delay

[← Back to the docs index](../README.md) · [Rack basics](../racks.md)

A delay repeats the sound after a short time, like an echo. Use it for a slapback on a vocal, a rhythmic echo, or to thicken a voice with a very short delay.

![The Delay rack](../images/rack-delay.png)

## The display

The panel draws the echoes as they will happen. Each peak is one repeat, and they get smaller as the feedback fades them away. The readouts show the delay time (for example `t = 77ms`), the feedback amount (`fb 0%`) and the filter setting on the echoes (`LP 5024Hz`).

## Controls

| # | Control | Range | Default | What it does |
|---|---------|-------|---------|--------------|
| 1 | **Time** | 1 to 2000 ms | 250 ms | The gap between the original sound and each echo. Short times (under 100 ms) give a thickening or slapback effect. Long times give distinct echoes. |
| 2 | **Feedback** | 0 to 100% | 40% | How much of each echo is fed back in to make the next one. At 0% you hear one echo. Higher values give more repeats. Take care above 80%, as the echoes can build up. |
| 3 | **Mix** | 0 to 100% | 30% | How loud the echoes are compared with the original sound. |
| 4 | **Spread** | 0 to 100% | 50% | How far the echoes are spread across the left and right speakers. 0% keeps them in the centre. 100% bounces them between the left and right speakers (ping-pong). |
| 5 | **Filter** | 0 to 100% | 50% | A low-pass filter on the echoes. Lower values make each repeat darker and softer, like a tape echo. Higher values keep the echoes bright. The readout under the knob shows the cut-off frequency. |

The channel buttons, preset arrows, **ON** and **X** are described in [Rack basics](../racks.md#the-rack-header).

## Presets

Eight presets: **Slapback**, **Quarter Note**, **Dotted 8th**, **Ping Pong**, **Tape Echo**, **Vocal Doubler**, **Room Slap** and **Long Ambient**.

## Tips

- For a quick thickening of a voice, use **Vocal Doubler**.
- Dark, fading echoes sit behind a voice better than bright ones. Turn **Filter** down.
- Put the delay **last** in the chain, or before a reverb, so the echoes get the same room sound as the voice.

[← Back to the docs index](../README.md)
