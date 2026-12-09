# Audio settings

[← Back to the docs index](README.md)

The Hijacker plays audio through its own engine and switches Blender's built-in audio off while the desk is open. That means Blender's own `Preferences → System → Audio` settings have no effect on it. The Hijacker has its own panel for choosing where sound comes out and how it stays in sync with the picture.

## Where to find it

There are two places, and both show the same settings:

1. **In the Node Editor:** click the **speaker button** at the right of the Node Editor header (or press **N**) to open the sidebar, then choose the **Tool** tab. The panel is called **The Hijacker: Audio**.
2. **In Blender's preferences:** `Edit → Preferences → Add-ons → The Hijacker` (when installed as an add-on).

![The Hijacker: Audio panel](images/audio-settings.png)

The settings are saved in a small file in Blender's config folder, not in the .blend. They follow you from project to project.

## Audio Output

| # | Control | What it does |
|---|---------|--------------|
| 1 | **Device** drop-down | Choose where The Hijacker plays: **System Default**, or a particular speaker, headphone or audio interface. The device is remembered by name, so it still works after you unplug and replug a USB interface. |
| 2 | **Refresh button** (circular arrows next to Device) | Re-scans for audio devices. Use it after plugging in headphones or an interface. |
| 3 | **Buffer Size** drop-down | How much audio is processed at a time. See the table below. |
| 4 | **Buffer readout** | Shows the delay in milliseconds for the buffer you picked (at 48 kHz), or "Driver picks the buffer size" when set to Automatic. |
| 5 | **Apply Now** button | Restarts the audio engine straight away with the new device and buffer size. Without it, changes apply the next time you open The Hijacker. |

| Buffer Size | When to use it |
|-------------|----------------|
| **Automatic** | Let the audio driver choose. Best for most setups. |
| 64 samples | Snappiest response. It crackles easily, so only on a fast machine with a good audio interface. |
| 128 samples | Very snappy. May crackle on busy projects. |
| 256 samples | Snappy. Fine on most modern machines. |
| 512 samples | Balanced. |
| 1024 samples | Safer against crackles, with a slightly slower response. |
| 2048 samples | Safest. Use it if you hear dropouts or crackling. |

## Sync

| # | Control | What it does |
|---|---------|--------------|
| 6 | **Latency Compensation** drop-down | Keeps the sound lined up with the picture and the playhead. |
| 7 | **Offset (ms)** (only when set to Manual) | Your own fixed delay, from 0 to 250 ms. |

| Latency Compensation | What it does |
|----------------------|--------------|
| **Automatic** | Starts the sound early by the output device's measured delay so it lines up with the picture. Best for most setups. |
| **Off** | No shift. Sound arrives late by the device's delay (about 10-40 ms on wired outputs and 100-250 ms on Bluetooth). |
| **Manual** | Uses your own offset instead of the measured one. Use it for Bluetooth headphones, TVs and receivers, whose delay the computer can't know. Nudge the offset until a clap on the timeline looks and sounds together. |

Latency compensation applies immediately, with no restart needed.

## Status

The Status box is marked **8** in the screenshot at the top of this page. Control 7 (**Offset**) only appears when Latency Compensation is set to **Manual**, so it is not shown.

The Status box shows live information while The Hijacker is open. When it is closed, it says "Hijacker is closed."

| Line | Meaning |
|------|---------|
| **Device** | The audio output actually in use. |
| **Sample rate** | The engine's sample rate (normally 48000 Hz). |
| **Output latency** | The delay between the engine and your speakers, in milliseconds. |
| **Dropouts since start** | How many times the audio ran out of data. Anything above 0 means crackles. Raise the buffer size. |
| **Master bus** | `ready` when the master fader and loudness meter are working. If it says the engine needs a rebuild, you are running an engine older than the add-on. |

## If something sounds wrong

- **Crackling or dropouts:** raise the buffer size one step (or use Automatic), then click **Apply Now**.
- **Sound is late on Bluetooth headphones:** set Latency Compensation to **Manual** and increase the offset, or use wired headphones.
- **No sound:** check the Device is the one you're listening on, click the refresh button, then **Apply Now**.
- **I changed the device but nothing happened:** click **Apply Now**, or close and reopen The Hijacker.

[← Back to the docs index](README.md)
