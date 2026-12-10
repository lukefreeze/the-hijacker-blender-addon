# Changelog

All notable changes to The Hijacker are listed here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [1.0.3]

### Fixed
- The timeline cursor could drift away from the audio during playback. The audio engine plays on its own clock, and Blender's default "Play Every Frame" sync mode makes the cursor fall behind whenever a frame takes longer than 1/fps to draw (1080p, 60 fps, strip effects, busy racks). The Hijacker now switches the scene to Frame Dropping while it plays, so the cursor follows real time and stays with the sound, and puts your setting back when you stop. "Sync to Audio" is replaced too, because the Hijacker turns off Blender's own audio device and Blender would have no audio clock to follow. If you change the sync mode during playback, Frame Dropping is put straight back.
- The Mixdown rack's "place on channel" setting was ignored in Mix mode: the mixdown always landed above every other strip. It now goes on the channel you choose, or the next free one up if that channel is already in use. "Auto" still places it above everything.
- Pressing Render on a Mixdown rack with no channel selected did nothing and said nothing. It now shows "no channel selected: click a channel button" on the rack and in the console.
- kNN-VC "add voice" failed on strips whose source is a video file (MP4, MOV) with "Format not recognised". The audio is now decoded with Blender's own decoder before it is converted, with the strip's trim applied.

## [1.0.2]

### Fixed
- Clicking knobs in a rack that sits below a Mixdown rack hit the wrong knob. The click zones assumed a Mixdown rack was 260 px tall instead of 320 px, so every knob below it was detected about one row too high. This showed up most on the Parametric EQ.
- The Parametric EQ's click zones on the default skin no longer drift from the drawn knobs (Freq and Q were up to 42 px off). The drawing and the click detection now share one layout function.

## [1.0.1]

### Fixed
- The Demucs rack now shows real download progress with Demucs 4.1.0 and later. Previously it sat on "Loading model" with no movement while the model downloaded from Hugging Face.

### Changed
- The Demucs rack installs `demucs==4.1.0` instead of the newest release, so everyone gets the version it has been tested with. Demucs 4.1.0 is the maintained fork and loads its models from Hugging Face.
- README, `THIRD_PARTY_NOTICES.md` and the roadmap now document each AI model's training data and licence. Demucs's pretrained weights are published for research use only, so treat the Demucs rack as non-commercial.

## [1.0.0]

First public release.

### Added
- A nine-channel mixing desk drawn inside Blender's Node Editor, with faders, gain, pan, EQ, mute, solo, peak meters, and a master section with loudness readouts (LUFS and true peak).
- A custom real-time C++ audio engine (PortAudio, bound to Python with pybind11) for Windows, macOS (Apple Silicon) and Linux.
- Effect racks: single-band and multiband compressor, 7-band EQ, reverb, noise gate and stereo delay, with presets.
- The Booster: boost clips by up to +40 dB, with a look-ahead limiter or with the limiter off.
- The Mixdown rack: render the whole mix, or every channel with its effects baked in, to WAV or FLAC.
- Five AI racks that download their own engines and models on first use: Demucs (stem separation), VoiceFixer (voice restoration), Whisper (subtitles), Piper (text-to-speech) and kNN-VC (voice conversion).
- Rack reordering, per-rack channel assignment, bypass, and instant removal of a rack during playback.
- The PACK-A-PUNCH skin mode, undo support, and a written how-to guide.

### Known limits
- The AI racks haven't been tested on Linux.
- Effects only play through The Hijacker's engine. To get them into a rendered video, bake them first with the Mixdown rack.
- Piper runs under Rosetta on Apple Silicon Macs.
- Whisper is for speech, not singing.
