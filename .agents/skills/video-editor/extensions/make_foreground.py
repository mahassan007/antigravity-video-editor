"""Create an alpha foreground from original video pixels for behind-person graphics."""
import argparse
from pathlib import Path
import shutil
import subprocess
import tempfile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("source", type=Path)
parser.add_argument("output", type=Path)
parser.add_argument("--fps", type=int, default=30)
parser.add_argument("--model", default="u2netp")
args = parser.parse_args()
if args.fps < 1 or args.fps > 120:
    parser.error("fps must be between 1 and 120")
if not args.source.is_file() or args.output.exists():
    parser.error("Provide an existing source and a fresh output path")
if args.output.suffix.lower() != ".webm":
    parser.error("Use a .webm output for VP9 alpha")
try:
    from PIL import Image, ImageFilter
    from rembg import new_session, remove
except ImportError:
    parser.error('Install the optional dependency with python -m pip install "rembg[cpu]"')
args.output.parent.mkdir(parents=True, exist_ok=True)
with tempfile.TemporaryDirectory(prefix="video-editor-matte-") as directory:
    root = Path(directory)
    subprocess.run(["ffmpeg", "-v", "error", "-i", str(args.source),
                    "-vf", f"fps={args.fps}", str(root / "%06d.png")], check=True)
    frames = sorted(root.glob("*.png"))
    if not frames:
        parser.error("Source yielded no frames")
    session = new_session(args.model)
    masked = root / "foreground"
    masked.mkdir()
    previous = None
    for frame in frames:
        with Image.open(frame) as source:
            rgb = source.convert("RGB")
            mask = remove(rgb, session=session, only_mask=True).convert("L")
            # Smooth the alpha only; preserve the original image's RGB pixels.
            if previous is not None:
                mask = Image.blend(mask, previous, 0.2)
            previous = mask
            mask = mask.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1))
            result = rgb.convert("RGBA")
            result.putalpha(mask)
            result.save(masked / frame.name)
    temporary = root / "foreground.webm"
    subprocess.run(["ffmpeg", "-v", "error", "-framerate", str(args.fps),
                    "-i", str(masked / "%06d.png"), "-c:v", "libvpx-vp9",
                    "-pix_fmt", "yuva420p", "-auto-alt-ref", "0",
                    "-an", str(temporary)], check=True)
    shutil.copy2(temporary, args.output)
print(f"Created {args.output}. Review moving hair, hands and occlusion before approving this matte.")
