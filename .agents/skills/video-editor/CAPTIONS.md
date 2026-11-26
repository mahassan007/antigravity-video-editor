# Captions and font selection

## Language choice

For Urdu or mixed speech, ask the user to choose Urdu script or Roman Hinglish before editing, unless the current brief already answers it. Roman Hinglish means Latin transliteration while retaining English terms. Preserve meaning and spoken language. For English footage use English unless the user requests a translation into Urdu or Roman Hinglish. Review translations against the original speech and retain timestamps for equivalent phrases. Record script, language, translation and fonts per job.

Use existing raw.srt if supplied. Otherwise use the verified local Whisper CLI with task transcribe and word timestamps where supported. Choose a suitable multilingual model for Urdu and mixed speech. Correct names, numbers and technical vocabulary. Do not convert English content into Hinglish without a translation choice.

## Font files

Read assets/fonts/CATALOG.md. Resolve selected font files explicitly rather than relying on a machine-wide font name. Load files with @font-face in HyperFrames and wait for document.fonts.ready before capture. In FFmpeg subtitle rendering use fontsdir and the actual font family name, checking the renderer's font selection log. If variable fonts fail in the installed renderer, create a local static instance using fontTools in the workspace .venv and verify it in the preview. Keep original bundled files.

Jameel Noori Nastaleeq may be used from a user's installed font or supplied local file when available. Show a fallback choice if absent. Bundled Noto Nastaliq Urdu is the default Urdu option.

## Urdu rendering

Keep Unicode text in logical reading order. Use a renderer with Arabic shaping and bidirectional layout, such as the verified browser pipeline or a suitable libass build. Do not manually reverse Urdu or apply reshaping twice. For mixed lines use an RTL container and explicit LTR spans for English runs in browser captions. Check punctuation, numerals, English acronyms and joined letters in the actual export.

Chunk at meaningful phrases, usually 3–7 words, adjusting for reading speed and speech. Use up to two lines and avoid flashing very short cues. Avoid overlapping cues, negative times and captions beyond duration. Remap all cues after cuts. Keep UTF-8 captions.srt as the portable sidecar and captions.ass or the editable browser composition for typography.

Start Nastaliq previews with generous line height around 1.8 and enough top/bottom padding, adjusting after measuring rendered bounds. Avoid letter spacing that breaks Urdu joining. Check ascenders, descenders, diacritics and both lines at export resolution. Keep captions clear of the face and platform controls. Show Urdu, mixed-language and English samples in font-preview.html so the user can choose visually.
