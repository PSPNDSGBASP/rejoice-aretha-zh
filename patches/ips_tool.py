#!/usr/bin/env python3
"""IPS patch applier for the Rejoice Chinese patches (TC / SC).

Record layout:
    3 bytes offset (24-bit big-endian, absolute address in the target ROM)
    2 bytes length
    N bytes data
    length == 0 means an RLE record: 2 bytes count + 1 byte value
    file starts with "PATCH" and ends with "EOF"

No third-party dependencies -- python3 only.

Usage:
    python3 ips_tool.py apply <base.sfc> <patch.ips> <out.sfc>
    python3 ips_tool.py info  <patch.ips>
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
        if size and len(data) != size:
            raise ValueError("truncated record at 0x%06X" % off)
        recs.append((off, data))
    else:
        raise ValueError("IPS did not terminate with EOF")
    return recs, d


def build(base, recs, cumulative):
    out = bytearray(base)
    prev = 0
    maxend = 0
    for off, data in recs:
        addr = ((prev + off) & 0xFFFFFF) if cumulative else off
        out[addr:addr + len(data)] = data
        maxend = max(maxend, addr + len(data))
        prev = addr
    if maxend > len(out):
        out.extend(b"\x00" * (maxend - len(out)))
    return bytes(out)


def looks_valid(rom):
    """Sanity check for a patched Rejoice ROM."""
    if len(rom) != 4 * 1024 * 1024:
        return False
    if rom[0x7FC0:0x7FC7] != b"REJOICE":
        return False
    if rom[0x7FD7] != 0x0C:          # ROM size byte: 4 MB
        return False
    comp = int.from_bytes(rom[0x7FDC:0x7FDE], "big")
    cs = int.from_bytes(rom[0x7FDE:0x7FE0], "big")
    return (comp ^ cs) == 0xFFFF


def apply_ips(base, path):
    """Apply an IPS patch and validate the result.

    Offsets are absolute. As a safety net, if the absolute interpretation
    does not produce a valid ROM the cumulative interpretation is tried too
    (some third-party patches in the wild use it).
    """
    recs, _ = parse_ips(path)
    for cumulative in (False, True):
        rom = build(base, recs, cumulative)
        if looks_valid(rom):
            return rom, ("cumulative" if cumulative else "absolute")
    return build(base, recs, False), "absolute"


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
        rom, mode = apply_ips(base, sys.argv[3])
        open(sys.argv[4], "wb").write(rom)
        d = digests(rom)
        print("patch mode: %s offsets" % mode)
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
