# Extension validation

Validated in the development environment on 2026-12-02.

- All 26 vendored video-use caption, FPS and orientation tests passed.
- Local Urdu/English word JSON converted to the video-use transcript shape and packed successfully.
- Filmstrip/waveform PNG generated from a synthetic clip and local transcript.
- Two selected ranges from a synthetic portrait source rendered into an MP4 with synchronized audio, 25 fps and portrait orientation.
- New Python helpers compiled and their CLI argument parsing was checked.
- Official Remotion skills checkout and agent-folder registration succeeded at the pinned commit.
- Remotion npm dependencies installed and TypeScript type checking passed.
- Remotion bundled the seven compositions successfully.
- Actual Remotion still/video export could not be completed in this environment: the system Chromium launcher was incomplete, the standard browser download timed out, and an alternative browser reached a Node network-interface enumeration error in Remotion's local render server. Run a preview render on the user's Windows computer before reporting graphics rendering ready.
- Optional rembg foreground extraction has not been tested on real person footage here. Model installation and real hair/hand boundary quality checks are still needed.
- Catalog has 45 recipes, of which seven starter compositions provide common building blocks. It does not imply all recipes are implemented or visually matched to the reference clips.
