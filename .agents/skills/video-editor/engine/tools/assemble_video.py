"""Apply tighten.py's kept intervals to original video and audio together."""
import argparse
import json
from pathlib import Path
import subprocess

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("source", type=Path)
parser.add_argument("cuts", type=Path)
parser.add_argument("output", type=Path)
args = parser.parse_args()
data = json.loads(args.cuts.read_text(encoding="utf-8"))
if data.get("holds"):
    parser.error("Inserted holds need a matching freeze-frame plan. Omit holds for talking-head jobs.")
segments = data["segments_kept"]
if not segments or any(a < 0 or b <= a for a, b in segments):
    parser.error("Invalid source intervals")
if args.output.exists():
    parser.error("Use a new output path")
args.output.parent.mkdir(parents=True, exist_ok=True)
temporary = args.output.with_name(args.output.stem + ".partial.mp4")
filters = []
labels = []
for i, (start, end) in enumerate(segments):
    filters.extend([
        f"[0:v]trim=start={start}:end={end},setpts=PTS-STARTPTS[v{i}]",
        f"[0:a]atrim=start={start}:end={end},asetpts=PTS-STARTPTS[a{i}]",
    ])
    labels.append(f"[v{i}][a{i}]")
filters.append("".join(labels) + f"concat=n={len(segments)}:v=1:a=1[v][a]")
try:
    subprocess.run([
        "ffmpeg", "-v", "error", "-nostdin", "-y", "-i", str(args.source),
        "-filter_complex", ";".join(filters), "-map", "[v]", "-map", "[a]",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac",
        str(temporary),
    ], check=True)
    temporary.replace(args.output)
finally:
    temporary.unlink(missing_ok=True)
