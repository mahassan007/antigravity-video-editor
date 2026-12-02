# Dependency setup

Use this procedure for an explicit skill install or setup request, and to recover missing dependencies before an edit. Run the checks and installations in the terminal. Reuse working compatible versions. Install current stable releases for missing components, selecting versions and builds compatible with the operating system, architecture, and Whisper dependencies.

## Windows

1. Check real executables using `Get-Command` and version commands. A WindowsApps store alias alone is insufficient proof of Python. Try the Python launcher and installed Python paths if the shell alias fails. Detect WinGet and the system architecture.
2. If Python is missing or incompatible, use the newest stable Python minor for which the current Whisper release and dependencies, including PyTorch, have compatible Windows builds for this system. Check official package and wheel availability before selecting the minor. If compatibility is uncertain or installation fails, try the next supported minor. With WinGet, install the matching exact `Python.Python.<major>.<minor>` package after confirming its ID, or use the official Python installer. Verify the real interpreter with its version command. Use the verified interpreter path if the shell still resolves to the store alias.
3. If FFmpeg or FFprobe is missing or the build lacks required features, use WinGet with the exact `Gyan.FFmpeg` package ID if it supports this machine. Otherwise use a compatible Windows build linked from ffmpeg.org. FFprobe ships with FFmpeg. Refresh PATH in the current shell or use the resolved executable directory. Check both version commands and verify the FFmpeg build lists the `libx264` encoder and `subtitles` and `scdet` filters.
4. Create or reuse the workspace's ignored `.venv` with the verified compatible Python. Use `& .\.venv\Scripts\python.exe -m pip install openai-whisper` if its Whisper import or CLI is missing. Use the venv interpreter explicitly, so shell activation and global pip are unnecessary. Verify the installed version and confirm `& .\.venv\Scripts\whisper.exe --help` works. Report the executable paths for future edits. Use the CPU for transcription when a usable GPU runtime is unavailable. Whisper can download the selected model on the first transcription.
5. If a shell still has an old PATH, reload its Machine and User PATH values or locate the installed binaries and invoke them by absolute path. If an installer needs user interaction, complete the other available steps and report exactly which action remains. Retry failed checks after addressing their cause.

## Other operating systems

Detect the OS and architecture. Use its supported package manager or official distribution for compatible Python and FFmpeg with FFprobe. Use a workspace-local `.venv` and its `bin/python` and `bin/whisper` executables. Apply the same version and FFmpeg capability checks.

## Report after setup

List the verified versions and executable locations, the full paths for all four workspace folders and both editing documents, and any remaining blocker. A setup-only request ends after verification and reporting. If an edit was requested, continue with the edit once its dependencies are ready.

## Visual editing setup

Check Node.js and npm, install a compatible current LTS runtime if missing, and verify HyperFrames with its version command and doctor. Use the official heygen-com/hyperframes setup instructions for the installed release and install matching core skills, including reverse-any-video and style-sampling. Resolve browser and media dependencies reported by doctor. Verify a small local motion render and retain its path and actual verification results.

Use the bundled font files in assets/fonts/. Generate and inspect font-preview.html under outputs/setup/, with all four families, mixed-language samples and Nastaliq line spacing. Confirm actual family selection and successful Urdu joining in the rendering engine. Correct font loading and clipping before declaring typography ready.

Read image-service.example.json and MOTION.md. Report whether a connected image-generation tool or configured custom HTTP service is available. Image generation may remain unconfigured while other editing features are ready. Never report a custom service connected until an actual sample image is returned and inspected.

## Reusable engine dependencies

Install engine/requirements.txt into the workspace .venv for faster-whisper, numpy and Pillow. Verify imports and multilingual transcription on a short clip. Read ENGINE.md for command paths. Read ONBOARDING.md and reuse existing choices. Generate brand/font previews before confirming changes to brand.json. The imported storyboard tool uses the installed HyperFrames CLI. Check its snapshot command syntax for the installed release before running. A source-only compile check does not establish browser/render compatibility.


## Additional editing tools

Follow EXTENSIONS.md. Use the existing .venv to run setup_extensions.py --python-deps --remotion-skills --remotion-runtime on a full extension setup request. Verify each component and report any failures. Remotion setup checks out the recorded official skill version locally. Use the installed HyperFrames CLI from PATH for imported engine package scripts. Report the actual CLI version and check a small render before declaring it ready.
