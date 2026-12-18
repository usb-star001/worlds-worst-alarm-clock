import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


MAX_BYTES = 1_048_576
MAX_DIM = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def check_png(path):
    """Mirror the sealed gate: whole PNG, <=1 MiB, <=1024x1024."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise SystemExit(f"artwork too large: {size} > {MAX_BYTES}")
    with open(path, "rb") as fh:
        head = fh.read(24)
    if not head.startswith(PNG_MAGIC):
        raise SystemExit("artwork is not a PNG")
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    if width > MAX_DIM or height > MAX_DIM:
        raise SystemExit(f"artwork too big: {width}x{height}")
    return width, height, size


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "artwork.png")
    width, height, size = check_png(src)
    os.makedirs("/output", exist_ok=True)
    dst = "/output/entry.png"
    shutil.copyfile(src, dst)
    # Verify the copy landed whole and identical in size.
    if os.path.getsize(dst) != size:
        raise SystemExit("copy size mismatch")
    print(f"wrote {dst}: {width}x{height} PNG, {size} bytes")


if __name__ == "__main__":
    main()
