"""Writes samples/my-game/save/save.dat for the my-game editor."""
import pathlib
import struct
import zlib

ITEMS = [3, 1, 0]  # Potion, Ether, Key: same order as editors/my-game/data/items.json

data = bytearray(0x40 + len(ITEMS) * 2)
data[0:4] = b"SAVE"
struct.pack_into("<IB", data, 0x08, 1500, 0)  # money, flags (bit 0: hard mode)
data[0x10:0x10 + 6] = "Rin".encode("utf-16le")
struct.pack_into(f"<{len(ITEMS)}H", data, 0x40, *ITEMS)
struct.pack_into("<I", data, 0x04, zlib.crc32(data[0x08:]))

out = pathlib.Path(__file__).parent / "save"
out.mkdir(exist_ok=True)
(out / "save.dat").write_bytes(data)
