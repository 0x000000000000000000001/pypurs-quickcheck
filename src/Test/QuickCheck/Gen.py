# pypurs: raw
import math
import struct


def float32ToInt32(n):
    if math.isnan(n):
        return 0x7FC00000
    try:
        packed = struct.pack("<f", n)
    except OverflowError:
        packed = struct.pack("<f", math.inf if n > 0 else -math.inf)
    return struct.unpack("<i", packed)[0]
