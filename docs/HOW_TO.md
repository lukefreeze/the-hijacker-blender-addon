# The Hijacker: quick-start guide

A written guide for people who would rather read than watch. It takes you from install to your first AI result. For a page on every knob, button and setting, see the [full documentation](README.md). For the list of features, see the [project README](../README.md).

**Contents:** [Install](#1-install) · [Open the desk](#2-open-the-desk) · [The mixing desk](#3-the-mixing-desk) · [Racks](#4-adding-and-managing-racks) · [Effect racks](#5-the-effect-racks) · [Booster](#6-the-booster) · [AI racks](#7-the-ai-racks) · [Mixdown](#8-mixdown) · [Undo](#9-undo) · [Troubleshooting](#10-troubleshooting)

---

## 1. Install

You need **Blender 4.5 or newer**. Blender 4.3 and older are not supported.

1. Download `TheHijacker-<version>.zip` from the [Releases page](https://github.com/lukefreeze/the-hijacker-blender-addon/releases).
2. Don't unzip it.
3. In Blender, open `Edit → Preferences → Add-ons`.
4. Click the **▼** menu at the top right of the Add-ons panel and choose **Install from Disk…** (or drag the zip into the panel).
5. Pick the zip and tick the box next to **The Hijacker**.

## 2. Open the desk

1. Switch any area to the **Node Editor**.
2. Click **The Hijacker** in that area's header.
3. The mixing desk appears and takes over audio playback from Blender.

Put audio strips in the Video Sequence Editor as normal. The strip on VSE channel 1 appears on desk channel 1, and so on.

![The mixing desk](images/desk-overview.png)

Choose where the sound comes out under [audio settings](audio-settings.md): click the speaker button in the Node Editor header, then the **Tool** tab of the sidebar.

## 3. The mixing desk

There are nine channels per desk, and each one matches a channel in the Video Sequence Editor. Each channel strip has a **volume fader**, a **gain** knob, **pan**, a three-band **EQ**, **M** (mute) and **S** (solo), a level meter, and **SENDS** buttons that route the channel into your racks. On the right is the **master** section with a master fader, a level meter, a clip light and loudness readouts (LUFS and true peak).

- [Every control on the mixing desk](mixing-desk.md)
- [The master section and meter](master-meter.md)

## 4. Adding and managing racks

Racks sit under the desk.

- **Add an effect:** click **+ ADD RACK EFFECT** and choose a rack.
- **Add an AI rack:** click **+ ADD AI RACK** at the bottom and choose one.
- **Choose which channels it affects:** use the channel buttons on the rack, or the **SENDS** buttons on the channel strips.
- **Presets:** step through them with the ◄ ► arrows on the rack's top bar.
- **Bypass:** click ON/OFF to hear with and without the effect.
- **Remove:** click the X. The effect stops straight away, even during playback.
- **Change the order:** click the number badge on a rack and pick its new position. Racks process in order, so a gate before a compressor sounds different to the other way round.

Full details are in [Rack basics](racks.md).

## 5. The effect racks

| Rack | What it does | Full page |
|------|--------------|-----------|
| **Compressor** (single-band) | Evens out loud and quiet parts. | [Compressor](racks/compressor.md) |
| **Compressor** (multiband) | Four bands compressed separately. | [Multiband Compressor](racks/multiband-compressor.md) |
| **EQ** | Boosts or cuts frequencies. Seven bands. | [Parametric EQ](racks/eq.md) |
| **Noise gate** | Silences hiss between words. | [Noise Gate](racks/noise-gate.md) |
| **Reverb** | Adds the sense of a room. | [Reverb](racks/reverb.md) |
| **Delay** | Repeating echoes. | [Delay](racks/delay.md) |

Tip: set the clip to loop and switch a rack on and off while you move one control at a time. That is the quickest way to learn what each control does.

A good order for a voice is **Noise Gate → EQ → Compressor**, then Reverb or Delay last.

## 6. The Booster

The Booster raises very quiet clips far beyond Blender's strip volume limit, up to **+40 dB**.

1. Add the **Booster** rack and assign the channel with the quiet clip.
2. Set the boost with the knob.
3. Choose the limiter: **LIMIT: ON** smoothly turns loud peaks down so you can boost a lot cleanly. **LIMIT: OFF** lets the signal go past full scale, which gives distortion on purpose.
4. Click **APPLY BOOST**. The boosted copy appears as a new strip on the next free channel, and the original is muted so you can compare.

With the limiter off, the boosted file is saved at full scale and the extra gain sits on the new strip's volume. It sounds the same, and the timeline waveform shows the boost. See the [Booster page](racks/booster.md).

## 7. The AI racks

All five AI racks start as an install screen. Click **Install Automatically** once. The rack downloads its engine and models from their official sources, with a live percentage. The first download can sit near 0% for a few minutes before it speeds up, and it can resume if your connection drops. After that it works offline. Nothing AI-related is bundled with the add-on.

They run in the background, so Blender stays usable, and results come back as new strips on your timeline. See the [AI racks overview](ai-racks/README.md).

### Split a song into stems ([Demucs](ai-racks/demucs.md))
1. Put the song on a channel and assign it to the Demucs rack.
2. Pick a model. The six-stem model also gives you piano and guitar.
3. Choose which stems you want, and whether to mute the original afterwards.
4. Leave the output channels on Auto, then click **SPLIT STEMS**.

### Clean up a voice ([VoiceFixer](ai-racks/voicefixer.md))
1. Put the noisy recording on a channel and assign the VoiceFixer rack.
2. Choose a restoration mode: **Standard**, **Smooth** (gentler) or **Aggressive** (cleans harder).
3. Choose an output channel and click **ENHANCE**. Mute and unmute the original and the result to compare.

### Add subtitles ([Whisper](ai-racks/whisper.md))
1. Choose the channel with the speech as the input channel, and an output channel for the subtitles.
2. Choose the model size (bigger is more accurate but slower), the language (or auto), and **Transcribe** or **Translate** (to English).
3. Pick the subtitle look: font, size, style and position.
4. Click **TRANSCRIBE**. Subtitle strips appear on the timeline, and you can also export an SRT file.

Whisper is built for speech. It won't do well on singing or dense music.

### Read text aloud ([Piper](ai-racks/piper.md))
1. Type your text in the script box and pick a voice.
2. Choose a **PLACE ON CHANNEL** number, then click **GENERATE**.

The starter voice is public domain. Other voices have their own licences, so check them before publishing.

### Change a voice ([kNN-VC](ai-racks/knn-vc.md))
1. Add a **reference voice**: a clean recording of the voice you want to sound like, from the timeline. Give it a name and add it to the list.
2. Pick the source channel (the voice to change) and the output channel.
3. Click **PREVIEW** to hear a quick version, or **GENERATE** to convert the whole clip and place it on the timeline.

A longer, cleaner reference gives a better result. Only use voices you have permission to use.

## 8. Mixdown

The **Mixdown** rack renders your timeline audio to a file without leaving Blender. See the [Mixdown page](racks/mixdown.md) for every setting.

- **Mix** sums all channels into one stereo file. **Bake** renders every channel on its own, with its effects applied.
- Formats are WAV (16, 24 or 32-bit float) or FLAC, at 44.1, 48 or 96 kHz.
- You can render the whole timeline or a custom range. It renders in the background.
- **Use this before you render a video.** Blender's own render can't hear the racks, so mix down first and render with the baked audio in the timeline.

## 9. Undo

Hijacker edits (fader moves, rack changes, mute and solo) are added to Blender's undo history, so Ctrl+Z works.

## 10. Troubleshooting

- **My audio effects aren't in the exported video:** Blender renders video with its own audio, which can't see The Hijacker's racks. To get the effects into a render, mix them down first. Use the **Mixdown** rack (see [section 8](#8-mixdown)) to bake all your channels, effects and parameters into audio files, which Blender can read at render time. Let the Mixdown rack mute or replace the original channels, so the render uses the baked audio and not the dry strips.
- **Crackling or no sound:** see [Audio settings](audio-settings.md#if-something-sounds-wrong) for buffer size, output device and latency.
- **Something doesn't work:** open the system console (`Window → Toggle System Console` on Windows) and copy what it says. Then [open an issue](https://github.com/lukefreeze/the-hijacker-blender-addon/issues) with the console text, your OS and your Blender version.
- **An AI rack won't install:** check your internet connection and try again. Installs resume where they left off.
- **Piper on an Apple Silicon Mac:** Piper runs under Rosetta. If macOS says the engine can't start, run `softwareupdate --install-rosetta`.
- **Linux:** the engine and mixing desk work, but the AI racks are untested there, so treat Linux as experimental.
- **Free disk space:** you can delete downloaded AI models from the AI Models & Storage panel (**+ ADD AI RACK → Settings**).
- **Not on a supported Blender:** you need 4.5 or newer.
