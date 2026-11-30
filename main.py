# One Word Monday (u-aldy998-one-word-monday-5ee29a92)
# Writes the one-word entry to /output/entry.txt (MAKEFUN_OUTPUT_DIR when set).
# Gate: 1 to 16 UTF-8 characters, not only whitespace.
import os

TEXT = "Respawn"

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
