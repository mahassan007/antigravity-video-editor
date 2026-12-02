# Antigravity Video Editor

My content studio

A workspace skill for editing short talking-head videos from your own footage, a reference, and reusable B-roll.

## Open in Antigravity

Clone this repository, then open the cloned folder as an Antigravity workspace. If using a ZIP, extract it and open the inner `antigravity-video-editor` folder. The entry point is `.agents/skills/video-editor/SKILL.md`.

Paste this into Antigravity:

> Install and set up the video-editor workspace skill. Follow its SETUP.md to install and verify all missing compatible dependencies. Show me the full workspace paths, then wait for my footage.

Install Python 3 and an FFmpeg build with FFprobe, H.264 encoding and the subtitles filter. For local transcription, install OpenAI Whisper in your Python environment with `python -m pip install openai-whisper`, or supply an SRT you already have. Use a vision-capable Antigravity session that can inspect extracted screenshots. If image inspection is unavailable, provide timestamped style notes or attach screenshots to the agent chat.

## Four folders

| Folder | Contents |
| --- | --- |
| `.agents/` | Skill, rulebook, brand sheet and reference-frame script |
| `inspiration/` | One subfolder per video. Add `raw.mp4`, `reference.mp4` and optional `brief.md` or `raw.srt`. |
| `b-roll/` | Reusable clips. Describe what is visible in each filename. |
| `outputs/` | Edit plan, captions and rendered MP4, organized by job and revision. |

Example job folder: `inspiration/broken-links/`. Copy `inspiration/BRIEF.template.md` to `inspiration/broken-links/brief.md` if you want to specify what to borrow from the reference. Once media is ready, ask:

> Use the video-editor skill to edit inspiration/broken-links and render the MP4.

Media and renders in these folders are ignored by Git by default. The rules and colors are editable starter defaults.

## Reference review workflow

The editor now presents a timestamped reference analysis before editing. Choose Urdu script or Roman Hinglish for Urdu/mixed speech, or English for English footage. Approve the style plan, then review a 5–8 second preview before the full render. Explicit job preferences are reused.

Four font families and their licenses are included under .agents/skills/video-editor/assets/fonts/. Setup creates a visual font preview. Jameel Noori Nastaleeq can be supplied locally.

The workflow includes modest exposure/color correction with facial identity preserved, approved background music with speech ducking, and editable HyperFrames graphics. Put a music track in the job folder or b-roll/music/. See WORKFLOW.md, CAPTIONS.md and MOTION.md beside SKILL.md for the full instructions.

For custom image generation, configure image-service.local.json using the provided example and provider documentation. A real endpoint and successful sample request are required. This repository supplies configuration and agent instructions for the service connection.

After updating, ask Antigravity to read the new skill, verify HyperFrames and font rendering, then analyze your reference and ask your caption preference.

## Additional editing tools and style catalog

The skill now includes browser-use/video-use's MIT editing helpers and a numbered catalog of 45 MIT effect recipes from inspiriflow/awesome-motion-graphics. Seven portrait Remotion starter compositions are included for titles, keyword captions, glass panels, reel orbit, reel wall, nested zoom and text behind the subject.

Read .agents/skills/video-editor/EXTENSIONS.md. To install the extra dependencies and the official Remotion skills, run with the workspace's .venv Python:

    python .agents/skills/video-editor/setup_extensions.py --python-deps --remotion-skills --remotion-runtime

Open extensions/motion-library/catalog.html relative to the skill folder to browse numbered styles. Catalog recipes require job-specific media and preview approval. Starter compositions provide a runnable foundation for common effects. Local Whisper remains available without a cloud transcription key. Optional ElevenLabs transcription and subject-matting models have separate configuration requirements. Remotion usage is subject to its own license terms.

See extensions/RESEARCH.md for reuse decisions and sources. An update installs code and instructions; the local agent must run the setup and render checks on the user's computer.
