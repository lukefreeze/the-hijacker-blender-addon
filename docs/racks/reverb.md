# Reverb

[← Back to the docs index](../README.md) · [Rack basics](../racks.md)

Reverb adds the sense of a space: the way sound bounces around a room, hall, cave or tiled bathroom. Use it to make a dry recording sound like it was made in a real place, or to blend a voice into a scene.

![The Reverb rack](../images/rack-reverb.png)

## The display

The panel shows the shape of the reverb tail, which is how the echo fades away over time. A long, slowly fading shape is a big space. A short one is a small room. The readout in the bottom right (for example `RT60 222ms`) is the decay time: how long it takes the reverb to fade by 60 dB.

## Controls

| # | Control | Range | Default | What it does |
|---|---------|-------|---------|--------------|
| 1 | **Room** | 0 to 100% | 50% | The size of the space. Higher values give a longer tail. |
| 2 | **Damp** | 0 to 100% | 50% | How much the high frequencies are absorbed as the sound bounces around. Low damping is bright and shiny, like a tiled bathroom. High damping is dark and soft, like a room full of curtains. |
| 3 | **Wet** | 0 to 100% | 30% | How much reverb you hear compared with the original sound. Start low. A little goes a long way. |
| 4 | **Pre-dly** (pre-delay) | 0 to 100% | 0% | A short gap between the dry sound and the start of the reverb. It keeps the voice clear in front of a large reverb. |
| 5 | **Width** | 0 to 100% | 100% | How wide the reverb spreads across the left and right speakers. Low values are closer to mono. |

The channel buttons, preset arrows, **ON** and **X** are described in [Rack basics](../racks.md#the-rack-header).

## Presets

29 presets, in groups:

- **Rooms:** Bathroom Tiles, Small Room, Medium Room, Large Room, Drum Room, Studio Live Room, Garage.
- **Halls:** Small Hall, Concert Hall, Cathedral, Church, Stadium, Outdoor Amphitheatre.
- **Plates:** Bright Plate, Dark Plate, Vintage Plate, Vocal Plate.
- **Springs:** Guitar Spring, Vintage Spring.
- **Chambers:** Echo Chamber, Vocal Chamber.
- **Special:** Slap Room, Tunnel, Cave, Parking Garage, Arena, Club, Long Ambient, Dry Ambience.

## Tips

- If a voice sounds muddy, lower **Wet**, or raise **Damp**.
- For a voice in a big space, add a little **Pre-dly** so the words stay clear.
- Put reverb **last** in the chain, after the compressor.

[← Back to the docs index](../README.md)
