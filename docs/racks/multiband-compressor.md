# Multiband Compressor

[← Back to the docs index](../README.md) · [Rack basics](../racks.md)

A multiband compressor splits the sound into four frequency bands and compresses each one separately. That lets you tame the boomy lows without squashing the highs, or smooth harsh upper mids without touching the body of a voice. It is also a good "master" processor for glueing a whole mix together.

![The Multiband Compressor rack](../images/rack-multiband.png)

## The four bands

| Band | Colour | Frequency range |
|------|--------|-----------------|
| **Low** | Blue | Below 120 Hz |
| **L-Mid** | Green | 120 Hz to 800 Hz |
| **H-Mid** | Yellow | 800 Hz to 5 kHz |
| **High** | Red | Above 5 kHz |

## Controls

Each band has its own column with the same controls, so the numbers below describe one band. Repeat them for all four.

| # | Control | Range | Default | What it does |
|---|---------|-------|---------|--------------|
| 1 | **Gain** fader (vertical, at the left of each band) | -12 to +12 dB | 0 dB | Turns the whole band up or down after compression. |
| 2 | **Thr** (threshold) | -40 to 0 dB | -18 dB | Level above which this band is compressed. |
| 3 | **Ratio** | 1:1 to 20:1 | 4:1 | How hard the band is turned down above its threshold. |
| 4 | **Knee** | 0.5 to 24 dB | 4 dB | How gradually compression starts. |
| 5 | **Atk** (attack) | 0.1 to 100 ms | 10 ms | How quickly it reacts. |
| 6 | **Rel** (release) | 10 to 1000 ms | 80 ms | How quickly it lets go. |
| 7 | **Gain** knob | -12 to +12 dB | 0 dB | Makeup for this band. |
| 8 | **Band label** (under each column) | n/a | n/a | The band name and its frequency range. |

The big display at the top shows the **spectrum** of the sound in coloured bands. Each band has a dot showing its threshold. The line through the dots shows how much each band is being turned down. The crossover points between bands are marked with thin vertical lines.

The channel buttons, preset arrows, **ON** and **X** work as in the other racks. See [Rack basics](../racks.md#the-rack-header).

## Presets

18 presets: Voice Over Clean, Voice Over Warm, Voice Over Bright, Male Voice, Female Voice, Narration, Podcast Ready, Broadcast, Dark Presence, Whisper Voice, Telephone MB, Loud & Proud, Gentle Master, Drum Glue, Master Bus, EXTREME Crush, Robot Voice MB and Underwater MB.

## Getting started

- For a voice, start with **Voice Over Clean** or **Narration**.
- To tame boominess, lower the **Thr** of the **Low** band and raise its **Ratio**.
- To tame harsh "s" sounds, lower the **Thr** of the **High** band.
- Mute the rack with **ON** now and then to check you are improving the sound.

[← Back to the docs index](../README.md)
