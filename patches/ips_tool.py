#!/usr/bin/env python3
"""IPS patch applier for the Rejoice Chinese patches (TC / SC).

IMPORTANT -- these .ips files are NOT standard 4-byte-offset IPS:
they use a 3-byte big-endian offset + 2-byte length + payload.
A size field of 0x0000 means an RLE record: 2-byte count + 1-byte value.
The file still starts with the ASCII "PATCH" and ends with "EOF".

Usage:
    python3 ips_tool.py apply <base.sfc> <patch.ips> <out.sfc>
    python3 ips_tool.py info <patch.ips>
"""
import hashlib
import sys
import zlib


def parse_ips(path):
    d = open(path, "rb").read()
    if d[:5] != b"PATCH":
        raise ValueError("not an IPS file: missing PATCH magic")
    recs = []
    i = 5
    while i < len(d):
        if d[i:i + 3] == b"EOF":
            break
        off = int.from_bytes(d[i:i + 3], "big")
        i += 3
        size = int.from_bytes(d[i:i + 2], "big")
        i += 2
        if size == 0:
            cnt = int.from_bytes(d[i:i + 2], "big")
            val = d[i + 2]
            i += 3
            data = bytes([val]) * cnt
        else:
            data = d[i:i + size]
            i += size
        if len(data) != size and size:
            raise ValueError("truncated record at 0x%06X" % off)
        recs.append((off, data))
    else:
        raise ValueError("IPS did not terminate with EOF")
    return recs, d


def apply_ips_3byte(base, path):
    recs, _ = parse_ips(path)
    out = bytearray(base)
    maxend = 0
    for off, data in recs:
        out[off:off + len(data)] = data
        maxend = max(maxend, off + len(data))
    if maxend > len(out):
        out.extend(b"\x00" * (maxend - len(out)))
    return bytes(out)


def digests(data):
    return {
        "size": len(data),
        "crc32": format(zlib.crc32(data) & 0xFFFFFFFF, "08x"),
        "sha1": hashlib.sha1(data).hexdigest(),
        "md5": hashlib.md5(data).hexdigest(),
        "sha256": hashlib.sha256(data).hexdigest(),
    }


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    cmd = sys.argv[1]
    if cmd == "apply":
        base = open(sys.argv[2], "rb").read()
        out = apply_ips_3byte(base, sys.argv[3])
        open(sys.argv[4], "wb").write(out)
        d = digests(out)
        print("wrote %s size=%d crc32=%s sha256=%s" %
              (sys.argv[4], d["size"], d["crc32"], d["sha256"]))
    elif cmd == "info":
        recs, raw = parse_ips(sys.argv[2])
        maxend = max((o + len(x)) for o, x in recs)
        print("records=%d ips_size=%d max_end=0x%06X (%d bytes)" %
              (len(recs), len(raw), maxend, maxend))
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
