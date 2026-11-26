# Reusable editing engine

The MIT-licensed engine under engine/ is adapted from Mohcen56/ytb-edit-kit. Keep engine/LICENSE and THIRD_PARTY.md. Read engine/tools/edit_kit/KINDS.md for supported shots. Run commands with the verified workspace .venv interpreter.

Install engine/requirements.txt during setup. It adds faster-whisper, numpy and Pillow. Use multilingual small rather than small.en. The word matcher now preserves Unicode including Urdu.

## Revision workflow

1. Use outputs/<job>/<revision>/engine-project as the engine's video folder. Run engine/tools/edit_kit/new_video.py with that path. Stage a COPY of the selected audio as audio/voice.mp3 and media under assets/. Keep original inputs.
2. Run tools/transcribe.py from that audio directory, using its absolute script path. It writes words.json with word timings.
3. For approved pause shortening, run tools/tighten.py there. It writes voice_tight.wav, words_tight.json and cuts.json. Before running, ensure source audio covers the same time origin as the source video.
4. For talking-head footage apply the same intervals to BOTH streams using tools/assemble_video.py source.mp4 audio/cuts.json revised.mp4. Inserted holds require a separate freeze-frame plan. Never replace original video audio with tightened audio while leaving the video uncut.
5. Write shots.py using the approved storyboard and exact spoken cue phrases. Run tools/edit_kit/build.py with the engine-project path. Word matches determine graphic onsets.
6. Run tools/edit_kit/storyboard.py with that path after checking the installed HyperFrames snapshot syntax. It uses the installed CLI, requires a fresh storyboard folder and produces one image per shot.
7. Obtain storyboard and preview approval. Render using the installed HyperFrames release and its supported CLI syntax.
8. Run tools/captions.py audio/words_tight.json captions --size 1080x1920 (or words.json when untrimmed). It reads this skill's brand.json. Correct Urdu/Roman text first according to CAPTIONS.md. For Urdu rendering, use explicit font files and inspect joining and spacing. Cue words remain in the original transcript language even when display captions are transliterated.
9. Run tools/edit_kit/final_check.py with the engine-project and final MP4. It re-transcribes multilingual audio and reports differences and loudness. Treat speech recognition mismatches as flags for manual listening. Supplement with WORKFLOW.md visual checks.

## Layout limits

Imported shot layouts are 1920x1080. For vertical reels, adapt the composition layouts to the approved portrait storyboard, using the existing HyperFrames workflow. tools/portrait.py can fit a complete landscape render inside 1080x1920 with padding, preserving proportions. This is a fallback and must be shown in the preview. It does not automatically rearrange complex layouts. Prefer custom portrait compositions for portrait-first motion graphics.

The engine provides reusable templates; it does not replace reference analysis, approval gates, original facial identity rules or caption choice. Avoid applying its upstream pace or sound defaults without the user's approval. Inspect generated HTML for brand/font loading and RTL requirements. Existing local fonts should be loaded according to CAPTIONS.md instead of assuming Google Fonts network access.
