"""Front Page — December 4, 2026 news collage publisher.

This little runner takes the finished collage that ships beside it and
places an exact duplicate at /output/entry.png, where the make.fun
harness expects to find it. Nothing is drawn, resized, or re-encoded
here: the picture is already done, so the only job is to move its bytes
faithfully from the bundle into the output folder.
"""

import os
import shutil
import sys


BUNDLED_PICTURE = "entry.png"
DESTINATION_FOLDER = "/output"
DESTINATION_PICTURE = os.path.join(DESTINATION_FOLDER, "entry.png")


def _folder_holding_this_script():
    """Return the directory this script was launched from on disk."""
    return os.path.dirname(os.path.abspath(__file__))


def _bundle_location():
    """Work out the full path of the collage bundled with this script."""
    return os.path.join(_folder_holding_this_script(), BUNDLED_PICTURE)


def _prepare_destination():
    """Make sure /output exists, creating it (and parents) if needed."""
    os.makedirs(DESTINATION_FOLDER, exist_ok=True)


def _sizes_agree(origin, target):
    """Confirm the copy landed whole by comparing file sizes in bytes."""
    return os.path.getsize(origin) == os.path.getsize(target)


def _duplicate_bytes(origin, target):
    """Stream the bundled file to its destination without touching a byte."""
    with open(origin, "rb") as incoming, open(target, "wb") as outgoing:
        shutil.copyfileobj(incoming, outgoing, length=1024 * 64)


def publish_collage():
    """Copy the bundled collage to /output/entry.png, byte for byte."""
    origin = _bundle_location()
    if not os.path.isfile(origin):
        print(f"bundled image missing: {origin}", file=sys.stderr)
        return 1
    _prepare_destination()
    _duplicate_bytes(origin, DESTINATION_PICTURE)
    if not _sizes_agree(origin, DESTINATION_PICTURE):
        print("copy size mismatch after writing output", file=sys.stderr)
        return 1
    print(f"wrote {DESTINATION_PICTURE} ({os.path.getsize(DESTINATION_PICTURE)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(publish_collage())
