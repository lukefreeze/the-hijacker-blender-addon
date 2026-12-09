# Parametric EQ

[← Back to the docs index](../README.md) · [Rack basics](../racks.md)

An equaliser (EQ) boosts or cuts parts of the frequency range. Use it to remove mud from a voice, add presence so speech cuts through, roll off rumble, or add some air. This one has seven bands and a live spectrum display, so you can see what you are changing.

![The Parametric EQ rack](../images/rack-eq.png)

## The graph

The big display shows frequency from 20 Hz on the left to 20 kHz on the right, and gain up and down (the middle line is 0 dB). The graph's vertical scale shows about plus and minus 18 dB, while the knobs can go further, to plus and minus 24 dB.

- The grey silhouette is the spectrum of the sound going in. The blue one is the sound coming out after the EQ.
- Each band has a coloured dot labelled **L**, **1** to **5**, or **H**. The dot sits at that band's frequency and gain.
- The thin coloured curves show each band's own contribution. The thick blue curve with the filled area under it is all the bands combined.

You change the bands with the knobs underneath. The dots and curves update as you turn them.

## The seven bands

| Band | Colour | Type | Starts at |
|------|--------|------|-----------|
| **L** | Blue | Low shelf (lifts or cuts everything below its frequency) | 80 Hz |
| **1** | Green | Bell (boosts or cuts around its frequency) | 250 Hz |
| **2** | Lime | Bell | 700 Hz |
| **3** | Yellow | Bell | 2 kHz |
| **4** | Orange | Bell | 5 kHz |
| **5** | Pink | Bell | 10 kHz |
| **H** | Purple | High shelf (lifts or cuts everything above its frequency) | 16 kHz |

## Controls

Every band has its own column of knobs, from top to bottom.

| # | Control | Range | What it does |
|---|---------|-------|--------------|
| 1 | **Gain** | -24 to +24 dB (0 dB = flat) | Boosts or cuts the band. The value is printed under the knob. |
| 2 | **Freq** | 20 Hz to 20 kHz | The centre frequency of the band (or the corner frequency of a shelf). |
| 3 | **Q** | 0.1 to 10 | How wide the band is. A low Q (0.1 to 0.7) is wide and gentle. A high Q (5 to 10) is narrow and surgical, good for removing a whistle or hum. Bands 1 to 5 only. |
| 4 | **shelf** label | n/a | On bands **L** and **H** the Q knob is replaced by this label. These two bands are fixed shelves with no Q control. |

The header also has the usual channel buttons, preset arrows, **ON** and **X**. See [Rack basics](../racks.md#the-rack-header).

## Presets

Five presets: **Presence Boost**, **Low Cut**, **Air**, **Mud Remove** and **Telephone**. Use one as a starting point, then adjust.

## Common jobs

| I want to... | Try this |
|--------------|----------|
| Remove rumble | Band **L**: cut by 12 dB or more with Freq around 80 to 120 Hz. Or use the **Low Cut** preset. |
| Clear muddy sound | Band **1** or **2**: cut 3 to 6 dB around 250 to 400 Hz. |
| Make speech cut through | Band **3** or **4**: boost 2 to 4 dB around 2 to 5 kHz. Or use **Presence Boost**. |
| Add air | Band **H**: boost 2 to 4 dB. Or use **Air**. |
| Remove a hum or whistle | Use a band with a high Q and cut 6 dB or more on the exact frequency. Sweep the Freq knob to find it. |

[← Back to the docs index](../README.md)
