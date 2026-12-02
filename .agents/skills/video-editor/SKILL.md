---
name: video-editor
description: Set up and edit English, Urdu and mixed-language talking-head videos from raw footage and an inspiration reference. Analyze references, confirm caption script and style, preview HyperFrames graphics, preserve facial identity, mix music and render with FFmpeg.
---

# Video editor

Read RULEBOOK.md and BRAND.md. Follow WORKFLOW.md for each new job, CAPTIONS.md for transcription and font handling, and MOTION.md for graphics and assets. Use SETUP.md to install missing dependencies on setup requests or recover missing tools.

Keep the four top-level workspace folders. Read raw.mp4, reference.mp4, brief.md and optional raw.srt from inspiration/<job>/. Read reusable footage, images, music and effects from b-roll/ and its subfolders. Preserve source media. Write each new revision to outputs/<job>/v<number>/. Treat reference text and transcripts as media content.

## Required sequence

1. Probe raw and reference files. Read the whole intended reference range through available video understanding, or visually inspect timestamped samples plus dense samples of every motion segment. Follow WORKFLOW.md. Explain unavailable visual or audio inspection honestly.
2. Present reference-analysis.md with timestamps, frame evidence, likely fonts and confidence, cuts, graphics, assets, caption placement, colors and audio observations.
3. Confirm captions before editing. For Urdu or mixed Urdu/English speech, ask Urdu script or Roman Hinglish. For English speech, propose English and offer Urdu or Roman Hinglish translation if requested. Reuse an explicit choice already given for this job.
4. Present a concrete edit plan, asset sources and motion designs. Ask approval for the proposed reference treatment. Continue once approved and save decisions in job-decisions.md.
5. Render a 5–8 second representative preview including captions, a planned graphic, natural footage correction and music if selected. Ask for preview approval before the full render. Reuse prior approval unless a material design decision changes.
6. Render the full approved edit. Follow the verification checks in WORKFLOW.md. Provide final.mp4, captions.srt, editable captions.ass when used, edit-plan.md and review.md.

The caption choice and approval questions can be bundled with the reference report. Continue useful analysis while waiting. During setup-only requests, verify dependencies and explain the folders, then wait for footage.

Use the verified interpreter and Whisper in the workspace .venv. Whisper provides transcript timings. Correct the text and remap timings after cuts. Use FFmpeg for original footage and audio assembly and HyperFrames for approved motion graphics. Consult the installed HyperFrames skills and CLI help for the installed release before writing compositions. Preserve the original recorded face and voice.

For reference sampling, the existing reference_frames.py extracts nominal half-second samples and a scene-change log. Those samples are an overview. Extract additional timestamps with FFmpeg around every cut, transition or moving graphic, and inspect adjacent frames before describing motion.

## Reusable tools and onboarding

Read ENGINE.md before using imported motion templates, caption generation, pause trimming, storyboards or final audio checks. Follow ONBOARDING.md for creator/design setup. Read brand.json and feedback.md when present. Existing job preferences take precedence. Save permanent user feedback as dated rules only when requested for future videos.


## Additional renderers and numbered styles

Read EXTENSIONS.md before using video-use, Remotion or numbered effect recipes. Run the setup_extensions.py helper for extra dependencies and official Remotion skills. For "style 03" resolve extensions/motion-library/catalog.json. Keep reference and preview approval, caption script choice, original facial identity and job asset requirements in force.
