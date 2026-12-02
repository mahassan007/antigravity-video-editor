"""Convert local word-timing JSON into video-use's Scribe transcript shape."""
import argparse
import json
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("words", type=Path)
parser.add_argument("output", type=Path)
args = parser.parse_args()
data = json.loads(args.words.read_text(encoding="utf-8"))
words = []
for segment in data:
    for word in segment["words"]:
        start, end = float(word["s"]), float(word["e"])
        if start < 0 or end < start:
            parser.error("Invalid word times")
        words.append({"type": "word", "text": word["w"], "start": start,
                      "end": end, "speaker_id": None})
if not words:
    parser.error("Transcript contains no words")
if args.output.exists():
    parser.error("Use a new output path")
args.output.parent.mkdir(parents=True, exist_ok=True)
args.output.write_text(json.dumps({"text": " ".join(w["text"] for w in words),
                                  "words": words}, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Wrote {len(words)} timed words. Speaker identification is unavailable in this local adapter.")
