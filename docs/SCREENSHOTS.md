# Screenshot checklist

Every image the docs use is listed here. Each one already exists as a grey **placeholder** with the same file name in `docs/images/`, so no page shows a broken image. To finish a page, take the screenshot and save it over the placeholder with the same name. Nothing else needs editing.

This file is for you, the author. You can delete it, or keep it for contributors.

## How to take them

- Use a clean scene with audio strips on a few channels, so the strips have names and the meters show something.
- **PNG**, not JPEG. Crop tightly to the item. Don't capture the Blender window around it.
- Aim for about **1600 px wide** for rack images (GitHub shows them up to about 900 px wide and lets people click for the full size). Taking them at a bigger UI zoom gives crisp text. Narrower items (the master, audio settings) can be smaller.
- **Hide anything personal** (reference voice names, file paths with your user name, and so on).
- Optional: draw small **numbered markers** (1, 2, 3...) on the image to match the numbers in the page's table. The tables are numbered left to right, then top to bottom, in the order the controls appear in the screenshot. If you skip the numbers, the tables still make sense, because each row names its control.

## The desk

| File | Page | What it should show |
|------|------|---------------------|
| `desk-overview.png` | mixing-desk, HOW_TO | The whole desk fitted to the screen, with a Noise Gate, EQ and Compressor loaded so the SENDS slots show lit buttons. Faders at different positions. |
| `desk-channel-strip.png` | mixing-desk | One full channel strip, top to bottom (M/S, Gain, SENDS, HIGH/MID/LOW, PAN, fader and value box), ideally with a rack send lit and the meter moving. |
| `master-meter.png` | master-meter | The master section while the timeline plays, so the meter and the M / S / I / LRA / TP readouts show numbers. |
| `master-collapsed.png` | master-meter | The master folded into its tab at the right edge. |
| `audio-settings.png` | audio-settings | The **The Hijacker: Audio** panel (Node Editor sidebar, Tool tab) with Audio Output, Sync and Status all visible. |

## Rack basics

| File | Page | What it should show |
|------|------|---------------------|
| `rack-add-popup.png` | racks | The **SELECT EFFECT** list open after clicking **+ ADD RACK EFFECT**. |
| `rack-add-ai-popup.png` | racks | The list open after clicking **+ ADD AI RACK**, including the Settings row. |
| `rack-header.png` | racks | The header bar of an effect rack: collapse arrow, number badge, name, preset arrows, ON, X, and the CHANNELS buttons. |

## Effect racks

Capture each rack fully expanded with at least channels 1 and 2 switched on, and some audio playing so the graphs show activity.

| File | Page |
|------|------|
| `rack-compressor.png` | racks/compressor |
| `rack-multiband.png` | racks/multiband-compressor |
| `rack-eq.png` | racks/eq (include the whole knob area at the bottom) |
| `rack-noisegate.png` | racks/noise-gate |
| `rack-reverb.png` | racks/reverb |
| `rack-delay.png` | racks/delay |
| `rack-booster.png` | racks/booster |
| `rack-mixdown.png` | racks/mixdown |

## AI racks

Capture them installed and idle (the main screen, not the install card).

| File | Page |
|------|------|
| `ai-install.png` | ai-racks/README: any AI rack showing its install screen with the **Install Automatically** button |
| `rack-piper.png` | ai-racks/piper |
| `rack-knnvc.png` | ai-racks/knn-vc (hide the reference voice names, or use a made-up name) |
| `rack-voicefixer.png` | ai-racks/voicefixer |
| `rack-whisper.png` | ai-racks/whisper |
| `rack-demucs.png` | ai-racks/demucs (use the six-stem model so Piano and Guitar are active) |

## Tip for repeat captures

The helper script `tools/hij_cap.py` can load a rack and take a clean screenshot of the Node Editor from inside Blender. Run it from Blender's Python console. It is optional, and you can delete it and the `tools/_job*.py` files if you don't want them in the repo.
