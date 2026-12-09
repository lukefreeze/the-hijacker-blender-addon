# Demucs (stem splitter)

[← Back to the docs index](../README.md) · [AI racks](README.md)

Demucs splits a song, or any mixed recording, into separate **stems**: drums, bass, vocals and other (and piano and guitar on the six-stem model). Use it to pull the vocals out of a track, remove music from under speech, or build a remix. It runs entirely on your computer, and the stems appear on free channels on your timeline.

![The Demucs rack](../images/rack-demucs.png)

## Controls

The numbers follow the screenshot from left to right.

| # | Control | What it does |
|---|---------|--------------|
| 1 | **Input channel buttons** (header) | Choose the channel with the song to split. The input channel is shown at the top of the model column (for example `IN CH 1`). |
| 2 | **MODEL list** | Four models. Click one to choose it. See the table below. |
| 3 | **Time hint** | A note under the model list says roughly how long a split takes, for example `~1-2 min`. |
| 4 | **Status screen** (STEMS panel) | Shows a three-step guide when you start (select the input channel, pick a model, pick which stems to split), then a summary of your choices: model, input channel, stems selected, channels available and whether the original will be muted. While it works it shows progress, and when finished it says Demucs is complete. |
| 5 | **Stem pads** (Drums, Bass, Vocals, Other, Piano, Guitar) | Click a pad to switch that stem **ON** or **OFF**. Only switch on the stems you need, because that saves time and timeline space. **Piano** and **Guitar** show **NA** and are greyed out unless the six-stem model is chosen. |
| 6 | **Channel steppers** (`-  auto  +`, under each pad) | The channel that stem is placed on. **auto** picks the next free channel. Use **-** and **+** to choose one yourself. |
| 7 | **FREE CH** readout | Lists the channels that are free for stems to go on, for example `FREE CH: 4 5 6 8 9 10`. |
| 8 | **OPTIONS panel** | A short description of the chosen model, and the **MUTE ORIGINAL** option: when on, the source strip is silenced once the stems are split, so you only hear the stems. |
| 9 | **READY light** | Shows the rack is idle and ready. |
| 10 | **SPLIT STEMS** | Starts the split. Work happens in the background, and you can keep using Blender. |

## The models

| Model | Stems | Notes |
|-------|-------|-------|
| **htdemucs** | Drums, bass, vocals, other | Fast. About 1 to 2 minutes. |
| **htdemucs_ft** | Drums, bass, vocals, other | Best quality for four stems. About 2 to 4 minutes. |
| **htdemucs_6s** | Drums, bass, vocals, other, **piano, guitar** | The only model with piano and guitar stems. About 2 to 4 minutes. |
| **mdx_extra** | Drums, bass, vocals, other | An alternative four-stem model. About 2 to 4 minutes. |

The models are downloaded the first time you use them, and they are between about 80 and 400 MB each.

## How to use it

1. Put the song on a channel and choose that channel as the input.
2. Pick a model. Choose **htdemucs_6s** if you want piano and guitar.
3. Switch on the stems you want. Leave the channel steppers on **auto**, or choose channels yourself.
4. Decide whether to switch on **MUTE ORIGINAL**.
5. Click **SPLIT STEMS**. The stems are added to the timeline when it finishes.

Tip: to remove the music from under speech, split with **htdemucs_ft**, switch on only **Vocals**, and mute the original.

[← Back to the docs index](../README.md)
