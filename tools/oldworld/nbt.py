"""Small NBT and region file writer. Standard library only.

Tags are plain Python values with a wrapper type for everything NBT tells apart.
"""

import gzip
import struct


class Tag:
    """A number or an array with its NBT type."""

    __slots__ = ("kind", "value")

    def __init__(self, kind, value):
        self.kind = kind
        self.value = value


NUM = {1: ">b", 2: ">h", 3: ">i", 4: ">q", 5: ">f", 6: ">d"}
ARRAY = {7: "b", 11: "i", 12: "q"}


def byte(v):
    return Tag(1, int(v))


def int_(v):
    return Tag(3, v)


def long(v):
    return Tag(4, v)


def double(v):
    return Tag(6, v)


def floats(*v):
    return [Tag(5, x) for x in v]


def kind_of(v):
    if isinstance(v, Tag):
        return v.kind
    if isinstance(v, bytes):
        return 8
    if isinstance(v, str):
        return 8
    if isinstance(v, dict):
        return 10
    if isinstance(v, list):
        return 9
    raise TypeError(type(v))


def _utf(s):
    # Strings are kept as bytes when they are not plain UTF-8, so nothing is lost.
    raw = s if isinstance(s, bytes) else s.encode("utf-8")
    return struct.pack(">H", len(raw)) + raw


def _write(out, v):
    k = kind_of(v)
    if k in NUM:
        out.append(struct.pack(NUM[k], v.value))
    elif k in ARRAY:
        out.append(struct.pack(f">i{len(v.value)}{ARRAY[k]}", len(v.value), *v.value))
    elif k == 8:
        out.append(_utf(v))
    elif k == 9:
        inner = kind_of(v[0]) if v else getattr(v, "kind", 0)
        out.append(struct.pack(">bi", inner, len(v)))
        for x in v:
            if kind_of(x) != inner:
                raise ValueError("mixed list")
            _write(out, x)
    else:
        for name, x in v.items():
            out.append(struct.pack(">b", kind_of(x)) + _utf(name))
            _write(out, x)
        out.append(b"\0")


def dump(root):
    """Bytes of a compound with an empty root name."""
    out = [b"\x0a\0\0"]
    _write(out, root)
    return b"".join(out)


def write_dat(path, root):
    with open(path, "wb") as f:
        f.write(gzip.compress(dump(root), mtime=0))


def write_region(path, chunks):
    """Writes (index, timestamp, compression, payload) entries."""
    where, when = bytearray(4096), bytearray(4096)
    body = []
    at = 2
    for i, stamp, comp, payload in chunks:
        raw = struct.pack(">IB", len(payload) + 1, comp) + payload
        n = (len(raw) + 4095) // 4096
        if n > 255:
            raise ValueError(f"chunk {i} is too large")
        body.append(raw.ljust(n * 4096, b"\0"))
        struct.pack_into(">I", where, i * 4, at << 8 | n)
        struct.pack_into(">I", when, i * 4, stamp)
        at += n
    with open(path, "wb") as f:
        f.write(bytes(where) + bytes(when) + b"".join(body))
