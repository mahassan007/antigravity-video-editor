# Beat plan storyboard: one still per shot (taken just after the shot's animation lands) on one contact sheet,
# each labelled with its number, kind and the words it starts on. Show it to the creator and wait for "go" before rendering.
# usage: python tools/edit_kit/storyboard.py <video folder>      (run build.py first)
# writes <video>/storyboard/storyboard.jpg (+ the single frames)
import json, pathlib, shutil, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

V = pathlib.Path(sys.argv[1]).resolve(); P = V / "project"; out = V / "storyboard"
shots = json.loads((V / "shot_times.json").read_text(encoding="utf8"))
ats = [round(min(s["t"] + 1.0, (s["t"] + s["e"]) / 2), 2) for s in shots]
out.mkdir(exist_ok=True)
if any(out.iterdir()): raise SystemExit("Storyboard exists. Use a new revision folder.")
npx = shutil.which("npx") or "npx"
subprocess.run([shutil.which("hyperframes") or "hyperframes", "snapshot", str(P), "--at", ",".join(map(str, ats)), "--no-end", "-o", str(out / "frames")], check=True)
frames = sorted((out / "frames").glob("*.png"))
if not frames or len(frames) != len(shots): raise SystemExit(f"Expected {len(shots)} frames, got {len(frames)}")
TW, TH, cols = 480, 270, 4
rows = (len(frames) + cols - 1) // cols
sheet = Image.new("RGB", (cols * (TW + 16) + 16, rows * (TH + 70) + 16), (24, 24, 24))
try: font = ImageFont.truetype("arial.ttf", 18)
except OSError: font = ImageFont.load_default()
dr = ImageDraw.Draw(sheet)
for q, (f, s) in enumerate(zip(frames, shots)):
    x, y = 16 + (q % cols) * (TW + 16), 16 + (q // cols) * (TH + 70)
    sheet.paste(Image.open(f).convert("RGB").resize((TW, TH)), (x, y))
    dr.text((x, y + TH + 6), f"{s['k']}  {s['kind']}  {s['t']:.1f}s", fill=(255, 210, 0), font=font)
    dr.text((x, y + TH + 30), ("\"" + s["at"] + "\"")[:52], fill=(220, 220, 220), font=font)
sheet.save(out / "storyboard.jpg", quality=88)
print(f"storyboard: {out / 'storyboard.jpg'} ({len(frames)} shots)")

