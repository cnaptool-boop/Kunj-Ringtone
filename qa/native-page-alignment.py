"""Check ELF PT_LOAD alignment of every 64-bit shared library in an APK.
This is a static check, not a physical 16 KB compatibility test."""
import struct
import sys
import zipfile

def alignment(data):
    assert data[:4] == b"\x7fELF" and data[4] == 2, "expected ELF64"
    end = "<" if data[5] == 1 else ">"
    phoff = struct.unpack_from(end+"Q", data, 32)[0]
    entsize, count = struct.unpack_from(end+"HH", data, 54)
    assert entsize >= 56 and phoff+entsize*count <= len(data)
    loads=[]
    for idx in range(count):
        pos=phoff+idx*entsize
        if struct.unpack_from(end+"I", data, pos)[0] == 1:
            loads.append(struct.unpack_from(end+"Q",data,pos+48)[0])
    assert loads, "no PT_LOAD"
    return min(loads)

with zipfile.ZipFile(sys.argv[1]) as apk:
    names=[x for x in apk.namelist() if x.startswith(("lib/arm64-v8a/","lib/x86_64/")) and x.endswith(".so")]
    for name in names:
        value = alignment(apk.read(name))
        print(f"{name}: minimum PT_LOAD alignment {value}")
        if value < 16384:
            raise SystemExit(f"FAIL: {name} has segment alignment below 16 KB")
    print(f"PASS static ELF alignment: {len(names)} 64-bit native libraries")
