# AI racks

[← Back to the docs index](../README.md) · [Rack basics](../racks.md)

The AI racks run machine-learning models on your own computer, in the background, so Blender stays usable. Results come back as new strips on your timeline. Nothing AI-related is bundled with the add-on. Each rack downloads its engine and models from their official sources the first time you use it.

| Rack | What it does | Page |
|------|--------------|------|
| **Piper** | Reads text aloud (text to speech). | [Piper](piper.md) |
| **kNN-VC** | Changes one voice to sound like another. | [kNN-VC](knn-vc.md) |
| **VoiceFixer** | Cleans up and restores noisy speech. | [VoiceFixer](voicefixer.md) |
| **Whisper** | Turns speech into subtitle strips. | [Whisper](whisper.md) |
| **Demucs** | Splits a song into drums, bass, vocals and more. | [Demucs](demucs.md) |

## First use: the install screen

A new AI rack shows an install screen if its engine isn't on your computer yet.

![An AI rack showing its install screen (Demucs shown here)](../images/ai-install.png)

Click **INSTALL AUTOMATICALLY** once. If you would rather install by hand, the screen also lists the exact terminal commands, each with a **COPY** button. The rack downloads what it needs and shows a live percentage. The first download can sit near 0% for a few minutes before it speeds up, and it can resume if your connection drops. After that it works offline.

Download sizes are roughly: VoiceFixer about 625 MB, kNN-VC about 1.3 GB, Demucs about 80 to 400 MB per model, and Whisper from small to large depending on the model size you choose. Some racks ask you to restart Blender once after installing. If yours does, restart and the rack is ready.

While a rack checks what is installed, it briefly shows "Checking ... installation". Wait a moment and the full rack appears.

## What every AI rack has

- The same **collapse arrow**, **number badge**, **ON** and **X** buttons as the effect racks. See [Rack basics](../racks.md#the-rack-header).
- A row of **channel buttons** (1-9). On most AI racks these choose the **source** channel, the audio the rack works on.
- A status line along the bottom that shows the engine, the settings in use and whether it is working.
- A progress display while it works. You can keep editing meanwhile.

## Managing the downloaded models

Click **+ ADD AI RACK** and choose **Settings**. The **AI Models & Storage** panel shows how much disk space the models use. Click **OPEN MODELS FOLDER** to see them, or delete models you no longer need.

## Using voices responsibly

Only convert or clone voices you have permission to use. Piper voices have their own licences, so check them before you publish.

[← Back to the docs index](../README.md)
