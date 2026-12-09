# Rack basics

[← Back to the docs index](README.md)

Racks are the effects and tools that sit under the mixing desk. Each group of nine channels has its own set of racks. A rack only affects the channels you assign to it, and racks run in order from the top down.

There are two kinds:

- **Effect racks** work on the sound live as it plays: [Compressor](racks/compressor.md), [Multiband Compressor](racks/multiband-compressor.md), [Parametric EQ](racks/eq.md), [Noise Gate](racks/noise-gate.md), [Reverb](racks/reverb.md), [Delay](racks/delay.md). The [Booster](racks/booster.md) and [Mixdown](racks/mixdown.md) are also in the effect rack list, but they are one-click tools that make new audio files.
- **AI racks** run machine-learning models in the background and put the result on your timeline: [Piper](ai-racks/piper.md), [kNN-VC](ai-racks/knn-vc.md), [VoiceFixer](ai-racks/voicefixer.md), [Whisper](ai-racks/whisper.md), [Demucs](ai-racks/demucs.md).

## Adding a rack

**Effect racks:** click **+ ADD RACK EFFECT** (the bar under the desk). A **SELECT EFFECT** list opens. Click the rack you want.

![The Select Effect list](images/rack-add-popup.png)

| Entry | Rack |
|-------|------|
| Single Band Compressor | [Compressor](racks/compressor.md) |
| Multiband Compressor | [Multiband Compressor](racks/multiband-compressor.md) |
| Parametric EQ | [Parametric EQ](racks/eq.md) |
| Reverb | [Reverb](racks/reverb.md) |
| Noise Gate | [Noise Gate](racks/noise-gate.md) |
| Delay | [Delay](racks/delay.md) |
| The BOOSTER!! | [Booster](racks/booster.md) |
| Mixdown | [Mixdown](racks/mixdown.md) |

**AI racks:** click **+ ADD AI RACK** (the red bar at the bottom of the group). A list opens with the five AI racks and a **Settings** row.

![The Add AI Rack list](images/rack-add-ai-popup.png)

| Entry | Rack |
|-------|------|
| Piper TTS - Text to Speech | [Piper](ai-racks/piper.md) |
| Voice Conversion kNN-VC (Beta) | [kNN-VC](ai-racks/knn-vc.md) |
| VoiceFixer - Speech Restoration (Beta) | [VoiceFixer](ai-racks/voicefixer.md) |
| Whisper - Speech to Text (Beta) | [Whisper](ai-racks/whisper.md) |
| Demucs - Source Separation (Beta) | [Demucs](ai-racks/demucs.md) |
| Settings | Opens **AI Models & Storage**: shows how much disk space the downloaded models use, has an **OPEN MODELS FOLDER** button, and lets you delete downloaded models to free space. |

## The rack header

Every effect rack has the same bar along the top:

![The header bar of an effect rack](images/rack-header.png)

*This rack is collapsed, so the preset selector (4) is hidden. It appears in the middle of the bar when the rack is open, as you can see on every rack page.*

| # | Control | What it does |
|---|---------|--------------|
| 1 | **▲ Collapse** | Folds the rack down to a thin bar so it takes less space. Click the arrow again to open it. The rack keeps working while collapsed. |
| 2 | **Number badge** | The rack's position in the chain. Click it and choose a new position from the list that opens. Racks process in order, so a gate before a compressor sounds different from a compressor before a gate. The same number appears in the desk's **SENDS** slots. |
| 3 | **Name or logo** | Which rack this is. |
| 4 | **◄ Preset ►** | Shows the current preset name. Click the arrows to step through the presets for that rack. Presets set all the knobs at once. Move any knob afterwards to fine tune. |
| 5 | **ON** | Switches the rack on or bypasses it. Use it to hear the sound with and without the effect. |
| 6 | **X** | Deletes the rack. The effect stops straight away, even during playback. |
| 7 | **CHANNELS** (1-9) | Which desk channels run through this rack. A lit button means that channel is sent through it. Click a button to switch it. These are the same switches as the **SENDS** slots on each channel strip. |

AI racks have the same collapse arrow, number badge, **ON** and **X** buttons, and their own channel buttons. Their presets and settings are described on each AI rack's page.

## Knobs

Drag a knob up or down to change it. The knob label and its current value are printed under it, for example `Threshold -37dB`. Changes are heard straight away while the timeline plays.

## Tips

- Put a [Noise Gate](racks/noise-gate.md) first, then an [EQ](racks/eq.md), then a [Compressor](racks/compressor.md) for a clean voice. Put reverb and delay last.
- Use the **ON** button and a looped clip to hear exactly what each rack is doing.
- Use [Mixdown](racks/mixdown.md) before you render video. Blender's own render can't hear the racks.

[← Back to the docs index](README.md)
