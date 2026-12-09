# Noise Gate

[← Back to the docs index](../README.md) · [Rack basics](../racks.md)

A noise gate turns the sound down when it falls below a level you set. Use it to silence the hiss, room tone and breathing between words, or to stop other instruments leaking into a drum microphone. When someone speaks, the gate opens. When they stop, it closes.

![The Noise Gate rack](../images/rack-noisegate.png)

## The display

The green panel is a live picture of the gate at work:

- The scrolling trace is the level of the incoming sound.
- The dashed orange line is the **threshold** (it is labelled, for example, `thr -30dB`). The gate opens when the sound goes above this line.
- The text in the bottom right says **gate open** or **gate closed**, and **GR** shows how many dB the gate is turning the sound down right now.

## Controls

| # | Control | Range | Default | What it does |
|---|---------|-------|---------|--------------|
| 1 | **Threshold** | -80 to 0 dB | -40 dB | The level at which the gate opens. Set it just above the noise you want to remove, and below your quietest wanted sound. |
| 2 | **Attack** | 0.1 to 100 ms | 5 ms | How quickly the gate opens once the sound passes the threshold. Keep it short so the start of words isn't cut off. |
| 3 | **Hold** | 0 to 500 ms | 50 ms | How long the gate stays open after the sound drops below the threshold. It stops the gate chattering open and closed on quiet words. |
| 4 | **Release** | 10 to 1000 ms | 100 ms | How quickly the gate closes after the hold time. A longer release sounds more natural, as word endings fade out. |
| 5 | **Range** | -90 to 0 dB | -90 dB | How much the gate turns the sound down when it is closed. At -90 dB it is silent. At around -12 dB the gate acts as a gentle **expander**, which lowers the noise without making it obvious that something is switching. |

The channel buttons, preset arrows, **ON** and **X** are described in [Rack basics](../racks.md#the-rack-header).

## Presets

20 presets in four groups:

- **Dialogue and vocals:** Dialogue Clean, Dialogue Natural, Vocal Gate, Breathy Vocal, Hard Vocal Cut.
- **Drums:** Drum Room, Snare Gate, Kick Gate, Overhead Gate, Drum Bleed.
- **Instruments:** Guitar Amp, Bass Gate, Piano Room.
- **Special and utility:** Tight Gate, Soft Gate, Room Noise Kill, Expander Light, Expander Hard, De-breath, Natural.

## Setting a gate

1. Assign the voice channel and pick **Dialogue Clean**.
2. Play a section where the person is silent. Raise **Threshold** until the display says **gate closed** during the gaps.
3. Play the speech. If the starts or ends of words are cut off, lower the threshold, shorten **Attack**, or lengthen **Hold** and **Release**.
4. If the switching is noticeable, raise **Range** to about -20 dB.

Put the gate **first** in the chain, before the EQ and compressor, so the compressor doesn't lift the noise.

[← Back to the docs index](../README.md)
