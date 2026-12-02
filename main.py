"""Cutest Kitten Picture Showdown entry.

The entry is one AI-generated picture: a tiny ginger kitten peeking out
of a crumpled brown paper shopping bag, only its round fluffy face and
one little paw visible over the bag's edge, huge amber eyes looking
straight at the camera, in warm afternoon window light. One clear idea
in the frame, readable at a single glance even at about 300 pixels
across: a kitten, a paper bag, a peek.

This program (Python 3.13, standard library only, no network, no
runtime key) copies the picture shipped beside it, entry.png, to the
output directory as /output/entry.png. It is deterministic: the output
bytes are always an exact copy of the shipped picture.

Before copying, the picture is verified against the competition gate:
a whole PNG (correct 8-byte signature), at most 1 MiB (1,048,576
bytes) and at most 1024 by 1024 pixels. After copying, the output is
verified byte-for-byte against the shipped picture by SHA-256, and
the run prints the picture's dimensions, size and SHA-256 so the
verification is visible in the log, plus a one-line "verified" summary
on stderr once the copy is confirmed identical. An empty
MAKEFUN_OUTPUT_DIR is treated as unset (the default /output), and
the program refuses to copy the picture onto itself if the output
directory is the directory the picture ships in.

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024


def read_png(path: Path) -> tuple[int, int, bytes]:
    """Read a PNG, return (width, height, raw bytes) or raise ValueError."""
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(
            f"entry.png is {len(data)} bytes, over the 1 MiB gate"
        )
    if data[:8] != PNG_SIGNATURE:
        raise ValueError("entry.png does not start with the PNG signature")
    if len(data) < 33:
        raise ValueError("entry.png is too short to hold a PNG header")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError(
            f"entry.png is {width}x{height}, over the 1024x1024 gate"
        )
    return width, height, data


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        print(f"entry.png not found beside {__file__}", file=sys.stderr)
        return 1
    try:
        width, height, data = read_png(source)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    source_hash = hashlib.sha256(data).hexdigest()

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    destination = out_dir / "entry.png"
    # Never copy the picture onto itself: if the output directory is
    # the directory the picture ships in, the destination is the
    # source, and there is nothing to write.
    if destination.resolve() == source.resolve():
        print("output entry.png would overwrite the shipped picture",
              file=sys.stderr)
        return 1
    shutil.copyfile(source, destination)

    # The run must write the same bytes every time: fail loudly if the
    # copy ever differs from the picture we ship.
    dest_hash = hashlib.sha256(destination.read_bytes()).hexdigest()
    if source_hash != dest_hash:
        print("copied entry.png differs from the shipped picture",
              file=sys.stderr)
        return 1
    print(f"verified: {width}x{height} PNG, {len(data)} bytes, "
          f"sha256 {source_hash} matches the shipped picture",
          file=sys.stderr)

    print(f"entry.png: {width}x{height}, {len(data)} bytes")
    print(f"sha256: {source_hash}")
    print(f"wrote {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
