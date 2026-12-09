# Whisper (speech to text)

[← Back to the docs index](../README.md) · [AI racks](README.md)

Whisper listens to speech and writes the words as **subtitle strips** on your timeline, timed to the speech. It can also translate speech into English, and export an SRT subtitle file. It is built for speech. It won't do well on singing or dense music.

![The Whisper rack](../images/rack-whisper.png)

The rack has three columns and a bar along the bottom.

## Left column: input, output and model

| # | Control | What it does |
|---|---------|--------------|
| 1 | **INPUT CHANNEL** (1-9) | The channel with the speech. Choose one. |
| 2 | **OUTPUT CHANNEL (TEXT STRIPS)** (1-9) | The VSE channel the subtitle strips are placed on. |
| 3 | **MODEL SIZE** (`◄ BASE ►`) | Steps through the model sizes: **TINY** (fastest, English only), **BASE** (good for English, the default), **SMALL** (good for many languages), **MEDIUM** (high accuracy) and **LARGE-V3** (best accuracy, slowest). Bigger models are more accurate but slower and need more memory and a larger download. |
| 4 | **Segment length** (`◄ 10s ►`) | The longest a single subtitle strip can be, from 5 to 30 seconds. Small values make more, shorter strips. Large values make fewer, longer strips. |

## Middle column: how the subtitles look

| # | Control | What it does |
|---|---------|--------------|
| 5 | **FONT** list (with **▲ ▼** arrows) | The fonts installed on your computer. Click one to choose it. Use the arrows to scroll. |
| 6 | **SIZE** (`-  40  +`) | The text size, from 12 to 200. The default is 48. |
| 7 | **STYLE** buttons: **B**, **I**, **U**, **SH**, **BOX** | Bold, italic, underline, shadow, and a box behind the text. Click to switch each on or off. You can use several together. |
| 8 | **POSITION**: **TOP**, **MID**, **BOT** | Where on the picture the subtitles appear. |

## Right column: language and options

| # | Control | What it does |
|---|---------|--------------|
| 9 | **AUDIO LANGUAGE** (`◄ Auto-detect ►`) | The language being spoken. **Auto-detect** works most of the time. If it guesses wrong, choose the language yourself. You can choose from Auto-detect plus 15 languages: English, German, French, Spanish, Italian, Japanese, Chinese, Russian, Portuguese, Dutch, Korean, Arabic, Hindi, Polish and Swedish. |
| 10 | **MODE**: **TRANSCRIBE** / **TRANSLATE→EN** | **Transcribe** writes the words in the language spoken. **Translate→EN** writes them in English. |
| 11 | **VAD FILTER** toggle | Voice activity detection. When on, silence is skipped before transcribing, which gives cleaner timing and fewer made-up words in quiet gaps. On by default. |
| 12 | **SRT EXPORT** toggle and **...** button | When on, also saves a standard `.srt` subtitle file. Click the **...** button to choose where it is saved. |
| 13 | **LAST RUN** | Shows a note about the most recent run. |
| 14 | **TRANSCRIBE** | Starts the job. Subtitle strips appear on the timeline when it is done. |

## Bottom bar

The status line shows what is happening, and then the chosen model, language, output channel, segment length, VAD state and mode. For example: `STATUS: READY | MODEL: BASE | LANG: Auto-detect | OUT CH 3 | SEG: 10s | VAD: ON | MODE: TRANSCRIBE`.

## How to use it

1. Choose the **INPUT CHANNEL** with the speech, and an **OUTPUT CHANNEL** for the subtitles.
2. Pick a **MODEL SIZE**. Try **BASE** first, then go bigger if there are mistakes.
3. Choose how the subtitles look: font, size, style and position.
4. Leave the language on **Auto-detect**, or choose it.
5. Click **TRANSCRIBE**. Whisper works in the background. Check the strips afterwards, as names and unusual words may need correcting.

[← Back to the docs index](../README.md)
