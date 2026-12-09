# Compressor (single band)

[← Back to the docs index](../README.md) · [Rack basics](../racks.md)

A compressor evens out loud and quiet parts. When the sound goes above the **threshold**, the compressor turns it down by an amount set by the **ratio**. Then **makeup** gain brings the overall level back up. Use it on voices so whispers and shouts sit closer together, or on drums to make them punchier.

![The Compressor rack](../images/rack-compressor.png)

## Controls

The numbers follow the screenshot from left to right, top to bottom. For the shared header buttons (collapse, number badge, preset arrows, ON, X, channel buttons) see [Rack basics](../racks.md#the-rack-header).

| # | Control | Range | Default | What it does |
|---|---------|-------|---------|--------------|
| 1 | **Threshold** | -40 to 0 dB | -18 dB | The level above which the compressor starts turning the sound down. Lower it to compress more of the signal. |
| 2 | **Ratio** | 1:1 to 20:1 | 4:1 | How hard the sound is turned down once it passes the threshold. At 2:1 every 2 dB over the threshold comes out 1 dB over. At 20:1 it is almost a limiter. |
| 3 | **Knee** | 0.5 to 24 dB | 4 dB | How gradually compression starts. A small knee is sudden and obvious. A large knee is smooth and natural. |
| 4 | **Attack** | 0.1 to 100 ms | 10 ms | How quickly the compressor reacts when the sound goes over the threshold. Fast attack catches every peak. Slow attack lets the start of each word or hit punch through. |
| 5 | **Release** | 10 to 1000 ms | 80 ms | How quickly the compressor lets go after the sound drops below the threshold. Too short can sound jumpy. Too long makes the sound feel squashed. |
| 6 | **Makeup** | 0 to 24 dB | 0 dB | Turns the whole sound up to make up for the volume lost to compression. |
| 7 | **Transfer graph** | n/a | n/a | The red line shows input level (across) against output level (up). The kink is where the threshold is, and the slope after it is the ratio. The faint shading behind the line is a live display of the sound coming in. |
| 8 | **GR meters** | n/a | n/a | The two bars on the right of the graph show **gain reduction**: how much the compressor is turning the sound down right now. Bars that never move mean nothing is going over the threshold. |

## Presets

Click the **◄ ►** arrows in the header to step through 15 presets: Vocal Compress, Gentle Glue, Drum Bus, Heavy Squash, Transparent, Broadcast Voice, Intimate Whisper, Telephone, Radio Ready, Vintage Tape, Dark Presence, Robot Voice, Underwater, Announcer and Whisper to Shout.

## Getting started

1. Assign the channel with the voice (or drums) using the channel buttons.
2. Choose **Vocal Compress** for speech.
3. Watch the **GR meters** while it plays. A few dB of reduction on the loud words is about right.
4. Raise **Makeup** until the compressed sound is as loud as the **ON/OFF** bypassed sound.

[← Back to the docs index](../README.md)
