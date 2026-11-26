# Reference review and delivery

## Evidence

Probe source dimensions, rotation, frame rate, duration and audio streams. Analyze the entire intended reference range, recording which interval was inspected. If the user names an excerpt, limit analysis to it. For long references, ask which part to study if unspecified.

Use direct video understanding when available. Otherwise inspect an overview of timestamped images, then sample each cut and graphic densely, typically 8–12 frames per second over short intervals. Preserve exact timestamps and source frame links in the report. Sample the beginning, middle and end of each shot. Increase density if motion remains ambiguous. Transcribe reference speech and inspect audio through an available audio-capable tool or playback. Waveform and loudness measurements support timing checks but do not establish music mood by themselves.

If visual inspection is unavailable, report that limitation and request accessible frames or style notes before reference-based design approval. Never describe extraction alone as watching the video. Mark uncertain observations. Identify fonts as likely matches unless metadata or provided font files establish an exact match.

## Reference report

Write reference-analysis.md with a table of timestamp, observed choice, supporting frame or audio evidence, confidence, proposed adaptation and required asset. Cover hook, shot lengths, cuts, framing, B-roll, fonts, caption chunks, line spacing, colors, highlights, motion entry/hold/exit, music and effects. List unknowns. Include a short list of what will appear in this user's edit and obtain their approval.

Save caption script, translation choice, selected font paths, music asset, natural correction and approved reference features in job-decisions.md. New user instructions override defaults. For revisions reuse confirmed decisions.

## Edit and preview

Transcribe raw footage, retain complete thoughts, remove false starts and remap all captions and overlays to the output timeline. Write source/output ranges in edit-plan.md. Map reference techniques to the actual meaning and duration of the raw speech.

Build the preview from a representative 5–8 second section, including a mixed Urdu/English line if present. Show the actual rendered preview, typography sample and before/after footage frames. Obtain approval before full rendering.

Apply modest exposure and white balance correction only where needed. Apply gentle sharpening only when it improves footage. Preserve facial geometry and natural skin tone. Exclude generative face reconstruction, beauty reshaping, skin whitening, eye enlargement, facial replacement and texture-erasing smoothing from this pipeline. Compare the same source timestamp before/after correction. Reduce corrections if they clip skin highlights or distort color.

## Music

Use a supplied music file in the job folder or b-roll/music/. If absent, propose an accessible licensed source and track before downloading, or ask the user for a track. Save source URL and license evidence in asset-sources.md. Confirm the track in the style plan. Preserve original speech, keep the bed clearly below it, and apply ducking during speech with FFmpeg sidechain compression or an equivalent envelope. Use fades and trim/loop at musical boundaries. Inspect speech intelligibility and output peaks. Apply limiting if required, and check for pumping and clipped words. Do not claim music has been added if no track exists.

## Full render and review

Render original footage and original edited audio through FFmpeg, compositing approved graphics and B-roll. Use H.264, yuv420p, AAC and the approved dimensions, fitting/padding to preserve framing unless the user approves a crop. Write to a temporary MP4 and rename after successful completion.

Probe the finished file, check full decode for errors, compare duration and streams, and inspect rendered frames at every cut, caption boundary, graphic and B-roll boundary. Check the complete output in playback where possible. Compare the reference report with the final edit in review.md, listing applied techniques and deliberate adaptations. Check caption readability and sync, Urdu joining and clipping, portrait appearance, audio continuity and music balance. Fix observed problems and rerender. Record checks that could not be performed. Never label an unplayed export as fully watched or approved.

Use ENGINE.md for repeatable CLI tools and reusable motion graphics. Create a visual storyboard before the representative preview and obtain approval for the shot plan. Use the same kept intervals on source audio and video. For vertical compositions, verify layout adaptation in the preview. Follow ONBOARDING.md to reuse brand choices and remember permanent feedback.

