"""news-image-20261205: one image summing up Saturday 5 December 2026.

The bundled file image.png (1024x1024, 33,466 bytes) is the entry:
a newspaper front page with six stories from 5 December 2026,
drawn with PIL and saved as a 256-colour palette PNG. This
program places that exact file at the grader output path. It uses
only the Python standard library, reaches no network, and writes
identical bytes on every run because it copies the bundled file
unchanged and then checks the copy against it.
"""

import hashlib
import os
import shutil
from pathlib import Path

BUNDLED = Path(__file__).resolve().parent / "image.png"
# Gate limits from the kit: whole picture at most 1 MiB, 1024 by 1024.
MAX_BYTES = 1048576
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def _digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _png_dimensions(path: Path) -> tuple:
    """Width and height from a PNG IHDR chunk, or (0, 0) if unreadable."""
    head = path.read_bytes()[:33]
    if len(head) < 29 or head[12:16] != b"IHDR":
        return (0, 0)
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    return (width, height)


def main() -> None:
    if not BUNDLED.is_file():
        raise SystemExit("bundled image.png is missing from the entry")
    destination_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    destination_dir.mkdir(parents=True, exist_ok=True)
    written = destination_dir / "entry.png"
    shutil.copyfile(BUNDLED, written)
    # The grader runs this program twice and requires both runs to
    # write the same bytes, so refuse to finish with a bad copy
    # instead of silently handing over a truncated file.
    if _digest(written) != _digest(BUNDLED):
        raise SystemExit("entry.png differs from the bundled image")
    # The gate refuses pictures over 1 MiB or larger than 1024x1024,
    # so refuse to finish with one instead of handing it over.
    if written.stat().st_size > MAX_BYTES:
        raise SystemExit("entry.png is over the 1 MiB gate cap")
    width, height = _png_dimensions(written)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise SystemExit(
            f"entry.png is {width}x{height}, "
            f"expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}")


if __name__ == "__main__":
    main()
