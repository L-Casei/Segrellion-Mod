"""Check the typed vertex buffers of IAF court meshes using only the standard library."""
from pathlib import Path
import math
import struct
import sys


def buffers(data):
    """Read the PDX property types before any numeric conversion."""
    if not data.startswith(b"@@b@"):
        raise ValueError("not a binary PDX file")
    pos = 4
    path = []
    fields = None
    while pos < len(data):
        if data[pos:pos+1] == b"[":
            if fields is not None:
                yield path[-2], fields
                fields = None
            start = pos
            while data[pos:pos+1] == b"[":
                pos += 1
            end = data.index(b"\0", pos)
            path = path[:pos-start-1] + [data[pos:end].decode("latin1")]
            pos = end + 1
            if path[-1] == "mesh" and len(path) >= 2:
                fields = {}
            continue
        if data[pos:pos+1] != b"!":
            raise ValueError(f"invalid property at {pos}")
        size = data[pos+1]
        name = data[pos+2:pos+2+size].decode("latin1")
        pos += 2 + size
        kind, count = struct.unpack_from("<cI", data, pos)
        pos += 5
        if kind == b"s":
            if count != 1:
                raise ValueError(f"unexpected string count for {name}")
            pos += 4 + struct.unpack_from("<I", data, pos)[0]
        elif kind in (b"i", b"f"):
            if fields is not None:
                fields[name] = (kind.decode(), count, pos)
            pos += count * 4
        else:
            raise ValueError(f"unknown type for {name}")
        if pos > len(data):
            raise ValueError(f"truncated {name}")
    if fields is not None:
        yield path[-2], fields


def validate(file):
    data = file.read_bytes()
    shapes = 0
    for shape, fields in buffers(data):
        shapes += 1
        vertices = fields.get("p", ("", 0, 0))[1] // 3
        if not 0 < vertices <= 65535:
            raise ValueError(f"{shape} invalid vertex count {vertices}")
        for key, width in (("p", 3), ("n", 3), ("ta", 4), ("u0", 2)):
            kind, count, pos = fields.get(key, ("missing", 0, 0))
            if kind != "f" or count != vertices * width:
                raise ValueError(f"{shape} {key} expected {vertices * width} floats, got {count} ({kind})")
            if not all(map(math.isfinite, struct.unpack_from(f"<{count}f", data, pos))):
                raise ValueError(f"{shape} non-finite {key}")
        kind, count, pos = fields.get("tri", ("missing", 0, 0))
        if kind != "i" or not count or count % 3:
            raise ValueError(f"{shape} invalid triangle array")
        if max(struct.unpack_from(f"<{count}I", data, pos)) >= vertices:
            raise ValueError(f"{shape} index outside vertex buffer")
    if not shapes:
        raise ValueError("no mesh data")
    return shapes


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1] / "gfx/models/court"
    files = list(map(Path, sys.argv[1:])) or sorted(root.glob("iaf_*/*.mesh"))
    if not files:
        sys.exit("No court meshes found")
    failed = shapes = 0
    for file in files:
        try:
            shapes += validate(file)
        except (ValueError, IndexError, OSError, struct.error) as error:
            failed += 1
            print(f"{file.name} - {error}", file=sys.stderr)
    print(f"{len(files)} court files, {shapes} valid shapes, {failed} failed files")
    sys.exit(int(failed != 0))
