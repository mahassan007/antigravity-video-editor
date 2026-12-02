# Motion graphics and image services

Use the verified HyperFrames CLI and its matching installed skills. Read its installed motion, media and reverse-video guidance and consult --help before selecting render commands. Install matching skills during setup.

For each reference graphic describe its layers, purpose, layout, font, colors, entry, hold, exit, timing and easing. Build an editable composition using the job's content. Use text, shapes, counters, charts and diagrams directly in HTML/CSS and the framework's timeline. Use assets when the visual actually needs them. Render a preview and inspect entry/hold/exit frames. Verify transparency and compositing on actual footage. Keep editable composition files in the revision folder.

## Assets

Inventory user images in the job folder and b-roll/. For missing assets, propose stock images with source/license records or a custom illustration with a concrete prompt. Record prompt, dimensions, transparency, intended timestamp and animation in asset-plan.md. Keep the same character/style across related illustrations when supported. Use user-approved asset sourcing from the style plan.

Read image-service.example.json for the configurable service contract. To connect a custom service, copy it to an ignored image-service.local.json in the workspace root and configure its endpoint, optional model, response mode and environment variable name. Set the API key locally using that environment variable. A local service may omit auth. Keep secrets out of prompts, reports and Git.

Check for an already connected image-generation tool first. If configured HTTP service is available, generate the job-specific request using the documented contract or supplied provider documentation. Use an HTTP client with a finite timeout. Send the bearer token only to the configured service endpoint. Check status and Content-Type before writing a PNG, JPEG or WebP. Support the configured response mode, either direct image bytes or JSON with data[0].b64_json, and validate that the decoded output opens as an image. Use a temporary file and atomically rename on success. For asynchronous services, follow their documented poll/status contract. Do not guess undocumented request fields or response schemas.

If the service uses another schema, adapt the request using its documentation before calling it. Save requests without credentials and asset results under outputs/<job>/<revision>/assets/. Inspect the image, then animate it with HyperFrames. Network failure, missing configuration or unusable image output must be reported. Keep a reusable prompt file for manual generation when no service is configured. Automatic custom image generation becomes operational only after a real endpoint/tool is configured and a sample request succeeds.

## Numbered effect library

Read extensions/motion-library/CATALOG.md and EXTENSIONS.md. IDs select an existing upstream recipe. Use Remotion compositions for effects that fit React, HyperFrames for existing HTML graphics, and FFmpeg/video-use for media assembly. A selected recipe still needs job-specific content and preview verification.
