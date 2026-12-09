# kNN-VC (voice conversion)

[← Back to the docs index](../README.md) · [AI racks](README.md)

kNN-VC changes how a voice sounds. You give it a **source** recording (what is said) and a **reference** voice (who it should sound like), and it re-speaks the source in the reference voice. It is a beta feature. Only use voices you have permission to use.

![The kNN-VC rack](../images/rack-knnvc.png)

## Controls

| # | Control | What it does |
|---|---------|--------------|
| 1 | **SOURCE** | Shows the channel whose audio will be converted (for example `CH 1`). Choose it with the channel buttons in the header row. |
| 2 | **REFERENCE VOICES** list | Your saved reference voices. Click a card to choose the voice to convert **to**. Each card has a small **▶** button that plays the reference so you can hear it. Scroll with the arrows above the list when you have more than four. |
| 3 | **SRC** channel buttons | Used when adding a new reference voice from the timeline. Pick the channel that holds a clean recording of the voice you want to copy. |
| 4 | **Name box** | The name to give the new reference voice. Click it and type. |
| 5 | **ADD TO VOICES >** | Saves the recording on the **SRC** channel as a new reference voice, using the name you typed. |
| 6 | **Info panel** (centre) | Shows the current state: "Ready to convert", which reference and which source are chosen, progress while it works, and any problem. |
| 7 | **GENERATE** | Converts the whole source clip and places the result on the timeline. |
| 8 | **▶ PREVIEW** | Converts a short sample so you can hear the result quickly before committing to the whole clip. |
| 9 | **◄ 2 ►** (output channel) | The VSE channel the converted audio is placed on. Use the arrows to change it. |
| 10 | **TOPK** knob | How many close matches the engine blends for each sound, from **2** to **8**. Low values (2) are sharper and closer to the reference voice but can sound rough. High values (8) are smoother but less like the reference. |
| 11 | **REF SECS** knob | The maximum length of reference recording to use, from **10 s** to **60 s**. Around 30 s is recommended. Longer references can give a better match but take longer. |
| 12 | **Status line** | Shows the engine (`KNN-VC`), source and output channel, chosen reference, TopK setting and whether it is running offline. The light on the right shows it is ready. |

## How to use it

1. **Add a reference voice.** Put a clean recording of the target voice on a channel. Choose that channel under **SRC**, type a name, and click **ADD TO VOICES >**. A clean, steady recording of around 30 seconds, without music or background noise, gives the best results.
2. **Pick the source.** Use the channel buttons in the header to choose the channel with the voice you want to change.
3. **Pick the reference.** Click its card in the list.
4. **Preview.** Click **PREVIEW** to hear a short conversion.
5. **Generate.** Choose the output channel with the arrows and click **GENERATE**.

A longer, cleaner reference gives a better result. If the converted voice sounds rough, raise **TOPK**. If it doesn't sound enough like the reference, lower it and try a longer reference.

[← Back to the docs index](../README.md)
