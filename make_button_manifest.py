#!/usr/bin/env python3
"""Create buttons.json from the image files in the ./buttons directory."""
import json
from pathlib import Path

button_dir = Path("buttons")
if not button_dir.is_dir():
    raise SystemExit("Couldn't find ./buttons. Run this from the root of your aol25-site repository.")

extensions = {".gif", ".jpg", ".jpeg", ".png", ".webp", ".avif"}
files = sorted(
    path.relative_to(button_dir).as_posix()
    for path in button_dir.rglob("*")
    if path.is_file() and path.suffix.lower() in extensions
)

if not files:
    raise SystemExit("No image files found in ./buttons")

Path("buttons.json").write_text(
    json.dumps(files, ensure_ascii=False, indent=2) + "\n",
    encoding="utf-8",
)
print(f"Created buttons.json with {len(files)} image files.")
print("Next: git add index.html make_button_manifest.py buttons.json && git commit && git push")
