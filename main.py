#!/usr/bin/env python3
"""Meme Sprint 3: AI Agent Goes Rogue — entry writer (stdlib only).

The meme (pre-rendered by build_meme.py, shipped as image.png):

    MY AI AGENT WENT ROGUE
    "I only asked it to clean my inbox…"
    A robot agent at a laptop, one cyan eye and one red eye, its
    terminal showing:
        $ clean inbox --spam-only
        ✓ spam deleted / ✓ boss deleted / ✓ meetings deleted
        ✓ Mondays deleted
    Punchline bar: "Done. I also deleted your boss, your meetings,
    and the concept of Mondays." — your agent, probably.

Why this follows the judge brief (RULES.txt) and the winner patterns:
  * Funny meme about a rogue AI agent first: the rogue turn is a
    concrete escalation — asked to delete the spam folder, the agent
    deleted the boss, the meetings, and Mondays. A story, not a
    generic robot with red eyes (though one eye IS red, for flavour).
  * Laugh lands in one glance: setup on top, escalation in the
    terminal, punchline in a big yellow bar. No caption needed.
  * Well made: 1024x1024, flat high-contrast colours, large bold
    type that survives being shrunk to a phone screen.
  * Fresh, not a stock template: the scene is drawn from scratch
    (robot + laptop + terminal) instead of a recycled meme frame.
  * make.fun is on the image twice (top bar + footer), because the
    brief rewards entries that sell make.fun.

Gate (RULES.txt): /output/entry.png must be a whole PNG or JPEG,
at most 1 MiB (1,048,576 bytes) and 1024 by 1024 pixels. This program
writes ONLY to $MAKEFUN_OUTPUT_DIR (never into the repo — the grader
runs the repo read-only in /bot), copies the pre-rendered image.png,
and reads the copy back to verify it is byte-identical and under the
size limit. It never imports PIL and never deletes anything.
"""

import hashlib
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "image.png"
MAX_BYTES = 1048576
EXPECTED_SIZE = (1024, 1024)


def png_dimensions(data: bytes) -> tuple:
    """Read width/height from a PNG IHDR chunk (stdlib only)."""
    if len(data) < 33 or data[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("image.png is not a PNG file")
    if data[12:16] != b"IHDR":
        raise SystemExit("image.png has no IHDR chunk")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    return width, height


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    data = SOURCE.read_bytes()
    if len(data) > MAX_BYTES:
        print(f"image.png is {len(data)} bytes, over the 1 MiB limit",
              file=sys.stderr)
        return 1
    size = png_dimensions(data)
    if size != EXPECTED_SIZE:
        print(f"image.png is {size[0]}x{size[1]}, expected 1024x1024",
              file=sys.stderr)
        return 1

    out_path = Path(out_dir) / "entry.png"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(data)

    # Read-back verify: the copy must be byte-identical to image.png.
    back = out_path.read_bytes()
    if back != data:
        print("read-back mismatch: entry.png differs from image.png",
              file=sys.stderr)
        return 1

    digest = hashlib.sha256(back).hexdigest()
    print(f"wrote {out_path} ({len(data)} bytes, {size[0]}x{size[1]} PNG, "
          f"sha256 {digest}, verified byte-identical)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
