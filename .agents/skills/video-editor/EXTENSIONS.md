# Additional renderers and effect library

## Sources and status

Read extensions/sources.json for pinned upstream revisions and the adjacent MIT licenses. video-use helpers and the 45 motion recipes are vendored. Official Remotion skills are installed locally by setup_extensions.py from their pinned upstream checkout. Remotion runtime versions are pinned in extensions/remotion/package.json and package-lock.json.

Use the main video-editor approval, caption-language, original-face and source-evidence rules for every backend. Upstream suggestions about parallel agents, cloud uploads, caption defaults or effects apply only when explicitly compatible with the job. Keep the source face and voice. Use uploaded clips only as style references unless the user authorizes their content in the output.

## Setup

Run with the workspace .venv interpreter from the workspace root:

    python .agents/skills/video-editor/setup_extensions.py --python-deps --remotion-skills --remotion-runtime

This installs the extra local Python dependencies, official Remotion guidance and React renderer. Remotion uses its own licensing terms. Review https://www.remotion.dev/docs/license/pricing for the user's personal or agency use. Runtime installation alone does not establish license eligibility.

The optional ElevenLabs transcription path needs a separately configured key. Keep local Whisper as the default. Optional person extraction uses rembg[cpu], downloads its selected model on first use and needs a quality review on real footage.

## video-use

Read extensions/video-use/README.md and helpers/render.py before generating an EDL. Use video-use for source ranges, synchronized AV edits, cut fades, overlays and cut-boundary review. Its renderer can be used locally without ElevenLabs.

Convert engine word timings into Scribe-shaped JSON with:

    python .agents/skills/video-editor/extensions/video-use/local_transcript.py <words.json> <revision>/transcripts/raw.json

This supplies word timing, but does not invent speakers or audio events. Use helpers/pack_transcripts.py --edit-dir <revision> for phrase review. Use helpers/timeline_view.py <source> <start> <end> --transcript <transcript> -o <frame.png> to inspect frames, waveform and text. Inspect the actual image with a vision tool before making reference claims.

Write an EDL with sources and ranges using the schema in render.py, then run helpers/render.py <edl.json> -o <new-final.mp4>. Use a new revision folder. For Urdu or custom captions, render with --no-subtitles and apply the approved ASS/browser captions afterward, because upstream subtitle defaults use English typography and uppercase chunks. Do not use automatic grading without a source-pixel before/after check.

## Remotion

Read the installed .agents/skills/remotion-best-practices/SKILL.md and its matching markup, Arabic text, local font and render guidance. The runnable portrait project is extensions/remotion/. Run npm install there during setup, then npm run compositions or npm run studio.

Seven compositions are included: HookTitle, KeywordCaption, GlassPanels, ReelOrbit, ReelWall, NestedZoom and TextBehind. They are adapted for user props and original footage, using the effect library's layered and projected-card recipes. Their preview defaults use placeholders; pass the real title, caption, colors, images and clip URLs as JSON props. Local project assets belong in public/ and must be referenced with staticFile or served URLs. Use original imagery and real data.

Example preview:

    npm run still -- HookTitle <revision>/hook.png --frame=20 --props=<job-props.json>
    npm run render -- GlassPanels <revision>/glass.mp4 --props=<job-props.json>

Props include title, caption, accent, background, fontFamily, rtl, images, backgroundVideo and foregroundVideo. Load the selected bundled font explicitly into the generated composition and await fonts before capture. RTL direction alone does not select a Nastaliq font. For Urdu use CAPTIONS.md and the official Arabic/local-font guidance.

TextBehind requires a validated transparent foregroundVideo. ReelOrbit and ReelWall can use that foreground to put cards behind the person. Foreground video is muted, so assemble the original speaker audio once afterward. Match the source dimensions, fit and timeline between original and foreground layers. Use dense frame review for hair, hands and layer ordering.

## Subject masking

Run extensions/make_foreground.py <source.mp4> <new-foreground.webm> --fps <job-fps> after installing rembg[cpu]. It extracts alpha while retaining original RGB pixels. The default lightweight model is a starting point, not a guarantee of hair-quality matting. Review at least five spread frames and moving boundaries; use an approved stronger model or user-supplied matte when the result is poor. The helper does not generate a real head landmark track. Effects whose recipes require head-track need measured tracking or a user-approved fixed layout before rendering.

## Numbered library and preview selection

Open extensions/motion-library/CATALOG.md or catalog.html. catalog.json contains stable IDs, needs, recipe paths and upstream preview links where supplied. Select by ID or name, read that recipe, identify missing assets, and prepare an approved storyboard. Seven runnable compositions cover common looks. The other recipes are detailed implementation specifications that the agent must build for each job before reporting them ready.

The provided previews illustrate upstream effects; do not place their sample mascot, numbers, music or creator footage in the user's edit. For exact examples from the uploaded reels, map the desired moments to recipes (reel-orbit, reel-wall, glass panels, text behind, rabbit-hole) and show a short faithful preview using the user's media. NestedZoom is a repeated-frame zoom. A seamless cross-image infinite zoom needs compatible nested images and a job-specific composition.

## Renderer choice

Use FFmpeg/video-use for media editing and review, HyperFrames for the existing HTML engine, and Remotion for layered React effects. Choose one graphics renderer per section and assemble using the shared output timeline. Require a small successful render before full export. Keep music, caption choice and original-face constraints consistent across backends.
