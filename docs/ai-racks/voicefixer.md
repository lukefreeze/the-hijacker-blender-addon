# VoiceFixer (speech restoration)

[← Back to the docs index](../README.md) · [AI racks](README.md)

VoiceFixer cleans up bad speech recordings. It rebuilds the voice with a neural vocoder, and it deals with noise, room echo, low-quality (low-resolution) recordings and clipping in one pass. Use it on phone recordings, noisy interviews and old clips. It is a beta feature. It works on speech, not music.

![The VoiceFixer rack](../images/rack-voicefixer.png)

## Controls

| # | Control | What it does |
|---|---------|--------------|
| 1 | **SOURCE** | Shows the channel that will be cleaned (for example `CH 1`). Choose it with the channel buttons in the header. |
| 2 | **STANDARD** | Restoration mode for most recordings. |
| 3 | **SMOOTH** | A softer restoration. It may change the character of the voice slightly. |
| 4 | **AGGRESSIVE** | Maximum restoration power. Use it on very bad recordings. It cleans hardest but alters the voice most. |
| 5 | **RESTORATION panel** (centre) | Shows the state: "Ready to restore", the source channel and the mode chosen, then progress while it works. |
| 6 | **ENHANCE** | Cleans the whole clip and places the result on the timeline. |
| 7 | **▶ PREVIEW** | Cleans a short sample so you can hear the effect before running the whole clip. |
| 8 | **OUT CH** (`◄ 2 ►`) | The VSE channel the cleaned audio is placed on. Use the arrows to change it. |
| 9 | **Info panel** (right) | A reminder of what it handles: noise, reverb, low-resolution recordings and clipping, in one pass. It outputs 44.1 kHz audio, uses your graphics card if it can (CUDA or MPS) and otherwise the CPU. |
| 10 | **Status line** | Shows the engine, source, output channel, mode and whether it runs offline. The light on the right shows it is ready. |

## How to use it

1. Put the noisy recording on a channel and choose that channel as the **SOURCE**.
2. Start with **STANDARD**. If the result is still rough, try **AGGRESSIVE**. If the voice sounds too processed, try **SMOOTH**.
3. Choose the **OUT CH**.
4. Click **ENHANCE**. The cleaned clip appears on the output channel.
5. Mute and unmute the original and the result to compare them.

The models are about 625 MB and download the first time you use the rack. Cleaning runs faster on a computer with a supported graphics card.

[← Back to the docs index](../README.md)
