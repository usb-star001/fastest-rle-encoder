import os

T01 = b"\x00" + b"\x01" * 255
TFF = b"\x00" + b"\xff" * 255
TDIG = bytes(range(49, 58)) + b"\x00" * 247
T_ONES = bytes(48 + ((p + 1) % 10) for p in range(256))
T_TENS = bytes(48 + (((p + 1) // 10) % 10) if p + 1 >= 10 else 0 for p in range(256))
T_HUND = bytes(48 + ((p + 1) // 100) if p + 1 >= 100 else 0 for p in range(256))
TBIG99 = b"\x00" * 99 + b"\x01" * 157
TBIG9 = b"\x00" * 9 + b"\x01" * 247
TNZ = b"\x00" + b"\x01" * 255
Z9 = b"\x00" * 9
Z256 = b"\x00" * 256


def encode(data):
    n = len(data)
    if not n:
        return b""
    if n == 1:
        return data + b"1"
    if data == data[0:1] * n:
        return data[0:1] + str(n).encode()
    x = int.from_bytes(data, "little")
    mask = ((x >> 8) ^ x).to_bytes(n, "little")[:n - 1].translate(T01)
    if b"\x00" not in mask:
        out = bytearray(b"1" * (2 * n))
        out[0::2] = data
        return bytes(out)
    sel = b"\xff" + mask.translate(TFF)
    letters = (x & int.from_bytes(sel, "little")).to_bytes(n, "little").translate(None, delete=b"\x00")
    parts = mask.split(b"\x01")
    runs = len(parts)
    if Z256 in mask:
        from array import array

        ab = array("I", list(map(len, parts))).tobytes()
        low = ab[0::4]
        hi = (
            int.from_bytes(ab[1::4].translate(TNZ), "little")
            | int.from_bytes(ab[2::4].translate(TNZ), "little")
            | int.from_bytes(ab[3::4].translate(TNZ), "little")
        )
        bigmask256 = hi.to_bytes(runs, "little")
        buf = bytearray(4 * runs)
        buf[0::4] = letters
        buf[1::4] = low.translate(T_HUND)
        buf[2::4] = low.translate(T_TENS)
        buf[3::4] = low.translate(T_ONES)
        mv = memoryview(buf)
        pieces = []
        prev = 0
        pos = 0
        while True:
            p = bigmask256.find(b"\x01", pos)
            if p < 0:
                break
            runlen = int.from_bytes(ab[4 * p:4 * p + 4], "little") + 1
            pieces.append(mv[prev:4 * p])
            pieces.append(letters[p:p + 1] + str(runlen).encode())
            prev = 4 * p + 4
            pos = p + 1
        pieces.append(mv[prev:])
        return b"".join(pieces).translate(None, delete=b"\x00")
    lens = bytes(map(len, parts))
    if Z9 not in mask:
        out = bytearray(2 * runs)
        out[0::2] = letters
        out[1::2] = lens.translate(TDIG)
        return bytes(out)
    bigmask = lens.translate(TBIG9)
    if bigmask.count(b"\x01") * 160 < runs:
        out = bytearray(2 * runs)
        out[0::2] = letters
        out[1::2] = lens.translate(TDIG)
        mv = memoryview(out)
        pieces = []
        prev = 0
        pos = 0
        while True:
            p = bigmask.find(b"\x01", pos)
            if p < 0:
                break
            pieces.append(mv[prev:2 * p + 1])
            pieces.append(str(lens[p] + 1).encode())
            prev = 2 * p + 2
            pos = p + 1
        pieces.append(mv[prev:])
        return b"".join(pieces)
    if b"\x01" in lens.translate(TBIG99):
        buf = bytearray(4 * runs)
        buf[0::4] = letters
        buf[1::4] = lens.translate(T_HUND)
        buf[2::4] = lens.translate(T_TENS)
        buf[3::4] = lens.translate(T_ONES)
    else:
        buf = bytearray(3 * runs)
        buf[0::3] = letters
        buf[1::3] = lens.translate(T_TENS)
        buf[2::3] = lens.translate(T_ONES)
    return bytes(buf).translate(None, delete=b"\x00")


def main():
    names = os.listdir("/input")
    name = names[0]
    for cand in names:
        if cand.endswith(".in"):
            name = cand
            break
    with open("/input/" + name, "rb") as fh:
        data = fh.read().rstrip(b"\r\n")
    out_id = name[:-3] if name.endswith(".in") else name
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + out_id + ".out", "wb") as fh:
        fh.write(encode(data))


main()
