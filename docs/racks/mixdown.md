# Mixdown

[← Back to the docs index](../README.md) · [Rack basics](../racks.md)

Blender's own video render can't hear The Hijacker's racks. The Mixdown rack solves that. It renders the audio from your timeline, with every rack and setting applied, into a sound file and puts that file back on your timeline. **Do a mixdown before you render a video.**

It renders offline, so the timeline doesn't have to play, and it runs in the background so Blender stays usable.

![The Mixdown rack](../images/rack-mixdown.png)

## Controls

The numbers follow the screenshot from left to right, top to bottom.

| # | Control | What it does |
|---|---------|--------------|
| 1 | **Render mode: mix to single file** | Adds up all the selected channels into one stereo file. Choose this for a finished soundtrack. |
| 2 | **Render mode: bake per channel** | Renders each selected channel to its own file, with that channel's racks and settings applied. Choose this to lock in the effects but keep your channels separate for later mixing. |
| 3 | **Output file** box and **save as…** button | Where the file is saved. In mix mode, click **save as…** to choose a folder and name. The box shows the path, or "click 'save as…' to set path" until you choose one. In bake mode it is an output *folder* instead, and the box says "click 'choose folder…'". |
| 4 | **Format: WAV / FLAC** | WAV is uncompressed. FLAC is smaller and still lossless. |
| 5 | **Sample rate: 44k / 48k / 96k** | 48k is right for video. 44k is the CD standard. 96k is for high-resolution work. |
| 6 | **Bit depth: 16 / 24 / 32f** | 16 is CD quality. 24 gives more headroom for mastering. **32f** is 32-bit floating point, which never clips. |
| 7 | **Range: full timeline** | Renders from the first frame to the last. |
| 8 | **Range: custom frames** | Renders only the frames between a **start** and an **end** you type. Click a box, type a frame number, press Enter. |
| 9 | **Frame readout** (for example `frames 0-781 (0:32)`) | Shows the frames and length that will be rendered. |
| 10 | **Place on channel** (`-  auto  +`) | Which VSE channel the result goes on. **auto** picks the next free channel. Use **-** and **+** to pick one. |
| 11 | **After render** | What happens to your original strips. Click to cycle through the choices (see below). |
| 12 | **render & import mixdown** | Starts the render. When it finishes, the result is placed on your timeline. |
| 13 | **Summary cards** (right) | Show the format and sample rate you chose, the duration, an estimated file size, and which channels are selected. |

The text at the bottom of the middle column says the .blend file is saved as a numbered backup (`yourfile_v001.blend`) before rendering. That way, you can always go back to your timeline as it was.

The channel buttons, **ON** and **X** are described in [Rack basics](../racks.md#the-rack-header). In Mixdown, the channel buttons choose which channels are rendered. The preset arrows aren't used here.

## After render

| Choice | What happens | Available in |
|--------|--------------|--------------|
| **mute originals** | The original strips are muted so only the mixdown plays. Easy to undo. | Mix and Bake |
| **keep active** | The original strips stay on, so you will hear them as well as the mixdown. Mute them yourself. | Mix only |
| **remove originals** | The original strips are deleted. (In bake mode, each original is replaced in place by its baked version.) | Mix and Bake |

## Getting your effects into a video

1. Add a **Mixdown** rack and switch on all the channels you want in the soundtrack.
2. Choose **mix to single file**, **WAV**, **48k** and **24**.
3. Click **save as…** and pick a name.
4. Leave **after render** on **mute originals**.
5. Click **render & import mixdown**.
6. Render your video in Blender as usual. It now uses the baked soundtrack.

[← Back to the docs index](../README.md)
