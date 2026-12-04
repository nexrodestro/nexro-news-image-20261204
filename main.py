#!/usr/bin/env python3
"""Stage the news-image-20261204 poster.

The poster itself is a fixed asset (entry.png, committed next to this file).
This program validates the asset strictly, then stages an exact copy of its
bytes into the output directory. It contains no rendering code: the image was
drawn once, by hand, and the entry is the PNG itself. Validation plus a
byte-for-byte copy keeps the staged file deterministic and reproducible.

Usage:
    python3 main.py [output-dir]

Output directory resolution, in order:
    1. $MAKEFUN_OUTPUT_DIR
    2. $OUTPUT_DIR
    3. argv[1]
    4. /output
"""

import os
import struct
import sys
import zlib

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1 << 20
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
EXPECTED_BIT_DEPTH = 8

# Colour type -> bytes per pixel for 8-bit images.
BPP = {0: 1, 1: 1, 2: 3, 3: 1, 4: 2, 6: 4}


def fail(message):
    print("error: %s" % message, file=sys.stderr)
    sys.exit(1)


def check(condition, message):
    if not condition:
        fail(message)


def parse_png(data):
    """Walk the chunk stream, returning (width, height, colour_type, idat)."""
    check(len(data) <= MAX_BYTES, "entry.png is %d bytes, over the 1 MiB limit"
          % len(data))
    check(data[:8] == PNG_SIGNATURE, "missing PNG signature")

    pos = 8
    first = True
    ihdr = None
    idat = bytearray()
    seen_iend = False

    while pos < len(data):
        check(len(data) - pos >= 12, "truncated chunk header at offset %d" % pos)
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        check(len(data) - pos - 8 >= length + 4,
              "truncated chunk %r at offset %d" % (ctype, pos))
        payload = data[pos + 8:pos + 8 + length]
        stored_crc = struct.unpack(">I", data[pos + 8 + length:pos + 12 + length])[0]
        actual_crc = zlib.crc32(ctype + payload) & 0xFFFFFFFF
        check(stored_crc == actual_crc,
              "CRC mismatch in %r chunk at offset %d" % (ctype, pos))

        if first:
            check(ctype == b"IHDR", "first chunk is %r, expected IHDR" % ctype)
            check(length == 13, "IHDR payload is %d bytes, expected 13" % length)
            first = False

        if ctype == b"IHDR":
            ihdr = struct.unpack(">IIBBBBB", payload)
        elif ctype == b"IDAT":
            idat.extend(payload)
        elif ctype == b"IEND":
            check(length == 0, "IEND payload is %d bytes, expected 0" % length)
            seen_iend = True
            pos += 12 + length
            break

        pos += 12 + length

    check(ihdr is not None, "no IHDR chunk")
    check(seen_iend, "no IEND chunk")
    check(pos == len(data), "trailing bytes after IEND")

    width, height, bit_depth, colour_type, compression, filter_method, interlace = ihdr
    return width, height, bit_depth, colour_type, compression, filter_method, interlace, bytes(idat)


def validate_png(data):
    width, height, bit_depth, colour_type, compression, filter_method, interlace, idat = parse_png(data)

    check(width == EXPECTED_WIDTH, "width is %d, expected %d" % (width, EXPECTED_WIDTH))
    check(height == EXPECTED_HEIGHT, "height is %d, expected %d" % (height, EXPECTED_HEIGHT))
    check(bit_depth == EXPECTED_BIT_DEPTH, "bit depth is %d, expected 8" % bit_depth)
    check(colour_type in BPP,
          "colour type %d is not a valid PNG colour type" % colour_type)
    check(compression == 0, "compression method is %d, expected 0" % compression)
    check(filter_method == 0, "filter method is %d, expected 0" % filter_method)
    check(interlace in (0, 1), "interlace method is %d, expected 0 or 1" % interlace)
    check(len(idat) > 0, "no IDAT chunk present")

    bpp = BPP[colour_type]
    expected_raw = height * (1 + width * bpp)
    try:
        raw = zlib.decompress(idat)
    except zlib.error as exc:
        fail("IDAT payload does not inflate: %s" % exc)
    check(len(raw) == expected_raw,
          "inflated IDAT is %d bytes, expected %d" % (len(raw), expected_raw))

    return width, height


def resolve_output_dir():
    for env in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(env)
        if value:
            return value
    if len(sys.argv) > 1:
        return sys.argv[1]
    return "/output"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(here, "entry.png")
    try:
        with open(source_path, "rb") as handle:
            data = handle.read()
    except OSError as exc:
        fail("cannot read %s: %s" % (source_path, exc))

    width, height = validate_png(data)

    out_dir = resolve_output_dir()
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        fail("cannot create output directory %s: %s" % (out_dir, exc))

    target = os.path.join(out_dir, "entry.png")
    try:
        with open(target, "wb") as handle:
            handle.write(data)
    except OSError as exc:
        fail("cannot write %s: %s" % (target, exc))

    # Round-trip check: the staged file must be byte-identical to the source.
    try:
        with open(target, "rb") as handle:
            staged = handle.read()
    except OSError as exc:
        fail("cannot re-read %s: %s" % (target, exc))
    check(staged == data,
          "staged file %s differs from source (%d bytes vs %d)"
          % (target, len(staged), len(data)))

    print("staged %d bytes to %s (%dx%d)" % (len(data), target, width, height))
    return 0


if __name__ == "__main__":
    sys.exit(main())
