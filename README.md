<p align="center">
  <img src="docs/HijackerLogo.png" alt="The Hijacker — Blender Audio Addon" width="480">
</p>

<p align="center">
A professional audio mixing and processing suite for Blender's Video Sequence Editor, powered by a custom C++ audio engine that runs entirely independently of Blender's native audio system.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Blender-4.5%20and%20newer-orange" alt="Blender 4.5 and newer">
  <img src="https://img.shields.io/badge/Tested%20on-Windows%20%7C%20macOS-blue" alt="Tested on Windows and macOS">
  <img src="https://img.shields.io/badge/Python-3.11%20%7C%203.13-green" alt="Python 3.11 and 3.13">
  <img src="https://img.shields.io/badge/Version-1.0.3-brightgreen" alt="Version 1.0.3">
  <a href="https://github.com/lukefreeze/the-hijacker-blender-addon/actions/workflows/engine-tests.yml"><img src="https://github.com/lukefreeze/the-hijacker-blender-addon/actions/workflows/engine-tests.yml/badge.svg" alt="Engine tests"></a>
  <a href="https://github.com/lukefreeze/the-hijacker-blender-addon/actions/workflows/build.yml"><img src="https://github.com/lukefreeze/the-hijacker-blender-addon/actions/workflows/build.yml/badge.svg" alt="Engine build"></a>
  <img src="https://img.shields.io/badge/License-GPL--3.0--or--later-blue" alt="License GPL-3.0-or-later">
</p>

> **Platform note:** The Hijacker is tested by hand on Windows (Blender 4.5, 5.2 and 5.3) and on macOS (Blender 4.5 and 5.1), including all the AI racks. On **Linux**, the engine and mixing desk load and play in Blender 4.5, but the AI racks haven't been tested there, so treat Linux as experimental for now. If something breaks, please [open an issue](https://github.com/lukefreeze/the-hijacker-blender-addon/issues) with the Blender console log.

<p align="center">
  <strong><a href="https://github.com/lukefreeze/the-hijacker-blender-addon/releases">⬇ Download the latest release</a></strong>
  &nbsp;·&nbsp;
  <strong><a href="docs/HOW_TO.md">📖 Read the how-to guide</a></strong>
</p>

<p align="center">
  <img src="docs/screenshot-desk.png" alt="The Hijacker mixing desk inside Blender, with the compressor, multiband compressor and EQ racks" width="760">
</p>

<p align="center">
  <strong><a href="https://youtu.be/Kw6Vz45Ia54">▶ Watch the 90-second overview</a></strong>
  &nbsp;·&nbsp;
  <strong><a href="https://youtu.be/DKoZqNTo2Qs">🎬 Watch the full tutorial (8 min)</a></strong>
</p>

---

## What Is The Hijacker?

Blender's built-in audio tools are limited to basic volume and pan — there's no per-channel DSP, no real-time processing, and no way to route audio through effects chains. The Hijacker replaces Blender's audio playback entirely with a custom C++ engine that gives you a full mixing desk and AI processing suite directly inside Blender.

**Under the hood:** a custom real-time C++ audio engine (PortAudio, with WASAPI on Windows, CoreAudio on macOS and ALSA on Linux) exposed to Python through pybind11, plus a GPU-drawn HUD built on Blender's `gpu` module. Most Blender add-ons are pure Python; this one does its mixing and DSP in native code.

The engine (`hijacker_engine.pyd` / `.so`) is a compiled C++ extension handling all audio I/O, mixing, and DSP natively — bypassing Python's GIL and Blender's `aud` limitations entirely. The UI is a GPU-drawn HUD living in Blender's Node Editor, rendered with Blender's `gpu` module — no external GUI frameworks and no native windows.

---

## Features

### Mixing Desk
- Full 9-channel mixing desk rendered directly in Blender's Node Editor
- Per-channel: volume fader (with dB readout), gain knob, stereo pan, mute, solo
- Real-time VU meters with peak hold
- Scrollable, scalable HUD — fits any screen size and zoom level
- PNG skin system — full visual reskinning via `ui/assets/skins/default/`
- Table background aesthetic — the desk sits on a virtual studio table surface

### DSP Racks (real-time, per-channel)
| Rack | Controls |
|------|----------|
| **Compressor** (single-band) | Threshold, Ratio, Attack, Release, Makeup, Knee |
| **Compressor** (multiband) | 4-band with independent controls per band |
| **7-Band Parametric EQ** | Low shelf, 5× parametric, high shelf |
| **Reverb** | Freeverb algorithm — Room, Damping, Width, Wet, Pre-delay |
| **Noise Gate** | Threshold, Attack, Release, Hold, Range |
| **Stereo Delay** | Time, Feedback, Mix, Ping-pong, LP filter |

All DSP racks support presets accessible via ◄ ► arrows in the rack rail.

### Mixdown Rack
Renders your timeline audio to a file without leaving Blender:

- **Mix** — all channels summed to one stereo file; **Bake** — every channel rendered on its own with its effects baked in
- WAV (16 / 24 / 32-bit float) or FLAC, at 44.1, 48 or 96 kHz
- Whole timeline or a custom range, with auto-versioned file names
- Renders in the background so Blender stays responsive, then can mute, replace or keep the original channels

### DSP Processing Racks (real-time or offline, per-channel)
In addition to the effect racks above:

| Rack | What It Does |
|------|-------------|
| **Booster** | Volume amplification far beyond Blender's strip volume cap (up to +40 dB). A look-ahead limiter keeps loud passages clean, so a very quiet clip can be brought up without the crunch. Switch **LIMIT: OFF** to push it into distortion on purpose. The result is saved as a new strip next to the original, and the timeline waveform shows the boost |

### Skins
The mixing desk and every rack are fully skinnable PNGs. Besides the default look there is a **PACK-A-PUNCH** skin mode, with its own rack artwork and a short intro transition the first time you switch to it.

### AI Racks (offline, background-threaded)
All AI racks run as background subprocesses — Blender stays fully responsive during processing. Each rack starts as an install screen: click once and it downloads its engine and models from their official sources (with a live percentage, resumable if your connection drops), then it becomes the working rack. Nothing AI-related is bundled in the add-on, and you can delete the downloaded models later from the add-on's settings.

| Rack | What It Does |
|------|-------------|
| **Voicefixer** | Voice restoration — repairs degraded, clipped or low-quality recordings |
| **Demucs** | Stem separation — splits a track into vocals, drums, bass, other, and adds each stem to the timeline. *Demucs's model weights are published for research use only, so treat this rack as non-commercial — see [Models and responsible use](#models-and-responsible-use).* |
| **KNNVC** | Voice conversion — converts recorded dialogue to a different voice, using a reference voice you supply |
| **Piper TTS** | Offline neural text-to-speech — one-click engine + starter voice download, then no internet or API keys needed. *The starter voice is public domain, so it is fine for commercial work — other catalogue voices vary, see [AI engines and models](#ai-engines-and-models).* |
| **Whisper** | Speech-to-text — transcribes audio and generates VSE subtitle strips |

Processing uses the strip as it sounds on your timeline (trim, volume and so on), and results come back as new strips. AI engines run in their own private Python environment, so they never touch Blender's own Python.

---

## Architecture

How the pieces fit together:

```mermaid
flowchart LR
    subgraph Blender["Blender (Python add-on)"]
        VSE["Video Sequence Editor<br/>strips and channels"]
        HUD["Mixing desk and racks<br/>(GPU-drawn UI)"]
    end
    subgraph Engine["C++ engine (pybind11)"]
        MIX["Real-time mixer"]
        DSP["DSP racks<br/>compressor, EQ, gate,<br/>reverb, delay"]
        MST["Master bus<br/>limiter and loudness"]
        OFF["Offline renderer"]
    end
    AI["AI racks<br/>Demucs, VoiceFixer, Whisper,<br/>Piper, kNN-VC<br/>(background processes)"]
    OUT["Speakers<br/>WASAPI, CoreAudio, ALSA"]
    FILE["Mixdown<br/>WAV or FLAC"]

    VSE -->|"audio and strip settings"| MIX
    HUD -->|"fader and rack changes"| DSP
    MIX --> DSP --> MST
    MST -->|"PortAudio"| OUT
    VSE -->|"selected channel"| AI
    AI -->|"results come back as new strips"| VSE
    HUD -.->|"Mixdown rack"| OFF
    DSP -.-> OFF
    OFF --> FILE
```

The add-on's file layout:

```
blender_sync/
  Loader.py                     ← Blender registration, sys.path bootstrap
  Racks.py                      ← All rack data, draw, hit-test, presets
  hijacker_native/              ← Compiled C++ engine, one folder per OS + Python version
    win_amd64_py311/ … py313/   ←   (.pyd — Blender 4.x / 5.x)
    macos_arm64_py311/ … py313/ ←   (.so)
    linux_x86_64_py311/ … py313/←   (.so)
  core/
    engine.py                   ← C++ extension import and lifecycle
    audio.py                    ← Playback handlers, seek, frame sync
    meters.py                   ← VU meter timer, peak hold, envelope cache
    properties.py               ← Blender PropertyGroups
    constants.py                ← All layout constants
    ai_*.py                     ← Per-AI-rack background processing modules
    audio_export.py             ← Mixdown / timeline-accurate audio export
  ui/
    mixer/
      mixer_hud.py              ← draw_callback_px, scrollbars, UI state globals
      interaction.py            ← Modal operator, hit testing, keyboard input
      channel_strip.py          ← One fader strip — all section draw logic
      draw_utils.py             ← GPU primitives, LED meter, numbox
      texture_cache.py          ← PNG → gpu.texture loader, SKIN_MAP
    assets/
      skins/default/            ← Active skin PNGs
      skins/working/            ← Development / source art (not distributed)
    racks/
      rack_base.py              ← Shared rack drawing utilities
      rack_comp.py              ← Compressor rack
      rack_eq.py                ← EQ rack
      rack_reverb.py            ← Reverb rack
      rack_noisegate.py         ← Noise gate rack
      rack_delay.py             ← Delay rack
      rack_demucs.py            ← Demucs rack UI
      rack_knnvc.py             ← KNNVC voice conversion rack UI
      rack_piper.py             ← Piper TTS rack UI
      rack_booster.py           ← Booster rack UI
      rack_voicefixer.py        ← Voicefixer rack UI
      rack_whisper.py           ← Whisper rack UI
      rack_mixdown.py           ← Mixdown rack UI
      install_panel.py          ← Shared install / progress screen for the AI racks
      *_pp.py                   ← PACK-A-PUNCH skin versions of the racks
  ai_engines/
    demucs/                     ← Demucs runner
    knnvc/                      ← KNNVC runner + voice models
    piper/                      ← Piper runner glue (the engine and voices are downloaded, not shipped)
    booster/                    ← (retired — the Booster now runs in core/booster.py + core/booster_dsp.py)
    hj_download.py              ← Resumable downloader shared by the AI racks
    voicefixer/                 ← Voicefixer runner
    whisper/                    ← Whisper runner
src/                            ← C++ engine source
  hijacker_audio_engine.cpp     ← PortAudio real-time engine, WAV reader
  hijacker_processor.cpp        ← DSP effect chain (EQ, comp, reverb, gate, delay)
  wrapper.cpp                   ← pybind11 Python bindings
  mixer_ui.cpp                  ← Stub (UI is GPU-drawn in Python)
  imgui/                        ← Dear ImGui (compiled into the engine build; UI itself is GPU-drawn in Python)
include/                        ← C++ headers
build.bat                       ← Windows build script (MSVC + vcpkg PortAudio)
.github/workflows/build.yml     ← GitHub Actions cross-platform CI builds
```

---

## Installation

### Requirements
- Blender 4.5 or newer. Tested on 4.5, 5.2 and 5.3 (Windows) and 4.5 and 5.1 (macOS). Older versions aren't supported: for example Blender 4.1's built-in Python lacks a file (`python3.dll`) that the Whisper package needs, and Blender 4.3 isn't supported either.
- Windows x64, macOS on Apple Silicon, or Linux x64 (see [Platform Support](#platform-support) for what has been tested where).
- An internet connection the first time you install an AI rack (the engines and models are downloaded, not bundled). Everything works offline afterwards.

### Install the release
1. Download the latest `TheHijacker-<version>.zip` from the [Releases](https://github.com/lukefreeze/the-hijacker-blender-addon/releases) page
2. In Blender: `Edit → Preferences → Add-ons`, then click the **▼ dropdown** in the top-right of the Add-ons panel and choose **Install from Disk...** (or just drag the zip into the panel)
3. Select the zip as downloaded — don't unzip it first
4. Enable the checkbox next to **The Hijacker**
5. Open a Node Editor area and click **The Hijacker** button in the header

New to it? The [full video tutorial](https://youtu.be/DKoZqNTo2Qs) walks through the desk, the racks and Mixdown, and the [90-second overview](https://youtu.be/Kw6Vz45Ia54) shows what it can do.

### Build from source (for contributors)
Only needed if you're working on the addon itself — everyone else should use the release zip above.
1. Clone the repo
2. In Blender: `Edit → Preferences → Add-ons`, dropdown → **Install from Disk...**
3. Point Blender at `blender_sync/Loader.py`
4. Enable **The Hijacker**

---

## Building the C++ Engine

The engine is pre-built for all platforms via GitHub Actions. If you need to build locally on Windows:

```bat
build.bat
```

Requires MSVC, Python headers (3.11 for Blender 4.x, 3.13 for Blender 5.x — see `build_py313.bat`), pybind11, and the PortAudio static lib. See `build.bat` for full dependency list.

Cross-platform builds (Windows / macOS / Linux) run automatically on every push to `main` (and the active development branch) via `.github/workflows/build.yml`. Download artifacts from the [Actions](https://github.com/lukefreeze/the-hijacker-blender-addon/actions) tab.

---

## Platform Support

| Platform | Engine build | Tested in Blender |
|----------|-------------|-------------------|
| Windows x64 | ✅ | ✅ Blender 4.5, 5.2 and 5.3 — everything, including all AI racks |
| macOS (Apple Silicon) | ✅ | ✅ Blender 4.5 and 5.1 — everything, including all AI racks |
| Linux x64 | ✅ | Engine and mixing desk load and play in Blender 4.5. The AI racks are untested on Linux |

### Known limits

- **Piper on Apple Silicon** runs under Rosetta, because Piper only publishes an Intel build for macOS. If macOS says the engine can't start, install Rosetta (`softwareupdate --install-rosetta`).
- **Whisper is for speech.** It transcribes spoken words well, but it isn't built for singing or heavily layered music.
- **First downloads can be slow to start.** The first time you install an AI rack, the model download can sit near 0% for a few minutes before it speeds up. It is resumable if your connection drops.
- **Effects and video renders:** Blender renders video with its own audio, which can't hear The Hijacker's racks. To get your effects into a rendered video, bake them first with the **Mixdown** rack, which writes the processed audio into files Blender can read at render time. See the [how-to guide](docs/HOW_TO.md#8-mixdown).
- **Blender's timeline waveform** can't draw anything above full scale, so when the Booster pushes a clip past 0 dBFS (LIMIT: OFF) it saves the file at full scale and puts the extra gain on the strip's volume. The sound is identical, and the waveform shows the boost with Blender's red overshoot marks.
- **Linux AI racks** (Demucs, Whisper, VoiceFixer, kNN-VC, Piper) haven't been tested. They may work; if they don't, please open an issue with the console log.

----------|-------------|-------------------|
| Windows x64 | ✅ | ✅ Blender 4.5 and 5.2 |
| macOS (Apple Silicon) | ✅ | Not yet tested |
| Linux x64 | ✅ | Not yet tested |

The AI racks are only tested on Windows so far. The Piper TTS rack has the code to fetch macOS and Linux engines, but those paths are untested.

---

## Roadmap

See [ROADMAP.md](ROADMAP.md) for the full development plan.

**Done:** the mixing desk, all DSP racks, the Mixdown rack, the Booster, the five AI racks, the PACK-A-PUNCH skins, undo support and save prompts, tested on Windows and macOS, and a single zip that picks the right engine for your OS and Blender at load time.

**Still to come:**
- [ ] Linux testing of the AI racks
- [ ] Save and recall a whole rack chain as one named preset (individual racks already have presets)

---

## License and Credits

The Hijacker is free software, licensed under the **GNU General Public License v3.0 or later** — see [LICENSE](LICENSE).

If you fork, modify or build on this project, the GPL requires you to keep it open under the same licence, and the author attribution in [NOTICE.md](NOTICE.md) must be preserved in your version's source and credits.

### About this project

The Hijacker was created by Luke Bridger, an animator, with AI assistance (Claude by Anthropic). I designed the tool and its look, directed the work, and tested it by hand throughout. Much of the code was written by AI under that direction, and AI tools were also used in making some of the artwork. It's released as open source so people can use it, learn from it and improve it.

### AI engines and models

The Hijacker **does not include any AI engine, model or voice**. The AI racks (Piper TTS, Demucs, kNN-VC, VoiceFixer, Whisper) download their software and model files from their official sources when you choose to install them, and each remains under its own licence. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). Voice models and voice-conversion tools carry their own usage terms — check them before publishing results, and only convert voices you have the right to use. See [Models and responsible use](#models-and-responsible-use) below for what is known about each model's training data.

**Commercial use:** the starter voice the Piper rack downloads (`en_US-ljspeech-medium`) is trained on public-domain data, so its output is free to use commercially with no royalties or credit. The rack can also download other voices from Piper's public catalogue, and those vary: some need credit (CC BY) and a few — including Lessac- and Ryan-based voices — are non-commercial only. The VoiceFixer models are CC BY 4.0, which requires credit. [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) has the details for each. The zip ships with that file and with the licence texts for the libraries compiled into the engine (PortAudio, pybind11, Dear ImGui).

### Models and responsible use

Everything the AI racks do runs on your own computer. Nothing you process is uploaded anywhere. The only network use is the one-time download of each engine and its models when you click install. Where a model's training data came from matters too, so here is what is known about each one.

| Rack | Model | What it was trained on |
|------|-------|------------------------|
| Piper TTS | Piper voices | Varies by voice. Each voice has its own dataset and licence on its model card. The starter voice is trained on LJ Speech, which is public domain |
| KNNVC | kNN-VC (vocoder) on WavLM-Large features | The vocoder was trained on LibriSpeech. WavLM-Large was pre-trained by Microsoft on about 94,000 hours of English speech from Libri-Light, GigaSpeech and VoxPopuli (per the WavLM paper) |
| Whisper | OpenAI Whisper, via faster-whisper | About 680,000 hours of audio and transcripts collected from the internet. OpenAI has not published the sources |
| Demucs | Demucs v4 (the htdemucs models) | MUSDB18-HQ plus an extra set of 800 songs that the authors have not named. The `mdx_extra` model was also trained on the MUSDB test set. MUSDB18 is a research dataset, and Demucs's author has said the weights are provided for scientific purposes only |
| Voicefixer | VoiceFixer models | The project's README does not list its training datasets. Its training repository points to a VCTK-based setup and has no per-dataset licence statement |

**Where the picture is incomplete.** For Piper and kNN-VC the data is yours to choose: you pick the voice, and you supply the reference voice. For Whisper, Demucs and VoiceFixer the code is MIT licensed and the model licences are listed in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md), but the training data is only partly documented. I can't confirm that every recording or song used to train them was licensed for that purpose, and I'd rather say so than imply it. If that matters for what you are making, especially commercially, check the upstream projects and decide for yourself.

**Demucs is the one to be careful with.** Its code is MIT licensed, but its author has stated publicly that the pretrained weights are *not* covered by that licence and are provided only for scientific purposes ([facebookresearch/demucs issue #327](https://github.com/facebookresearch/demucs/issues/327)). The Hugging Face model cards that Demucs 4.1.0 downloads from carry no licence at all: the MIT tag was removed from them in 2026, and questions there about commercial use are unanswered. The Hijacker doesn't bundle or redistribute the weights, but if you use the Demucs rack for paid or commercial work you are relying on terms nobody has granted. Use it for personal, educational and research projects, and for commercial work either get permission from the Demucs author or separate stems another way.

**Voice conversion and consent.** The KNNVC and Piper racks can imitate or synthesise a human voice. Only convert to voices you own or have clear permission to use. Don't use them to impersonate someone, to mislead people, or to make audio that could be mistaken for a real recording of a person who did not say it.

**Known limitations.** Whisper can produce text that wasn't spoken, can repeat itself, and is less accurate for some languages and accents, so check transcripts before relying on them. Demucs stems can bleed into each other, and the experimental guitar and piano stems more so. VoiceFixer's own documentation says it only sometimes works on seriously degraded real-world speech, so compare the result with your original.

### Thanks

The PACK-A-PUNCH skin mode is a tip of the hat to *Call of Duty* for the idea; this project isn't affiliated with Activision.

Thanks to [Blender Frenzy](https://www.youtube.com/watch?v=vx9D_oWthXY) on YouTube, whose video on fast editing in Blender's Video Sequence Editor got me started editing in the VSE.
