"""The verified 0x400-byte reverse storage codec."""

from __future__ import annotations

from .errors import BuildError


def _address_sum(index: int) -> int:
    """The loader adds HIGH(DE)+LOW(DE), with DE = index + 1."""
    de = index + 1
    return ((de >> 8) + (de & 0xFF)) & 0xFF


def encode_byte(decoded: int, index: int, correction: int) -> int:
    return (decoded + _address_sum(index) - correction) & 0xFF


def decode_byte(raw: int, index: int, correction: int) -> int:
    return (raw - _address_sum(index) + correction) & 0xFF


def encode_block(decoded: bytes, correction: int) -> bytes:
    if len(decoded) != 0x400:
        raise BuildError(f"reverse codec requires exactly 0x400 bytes, got {len(decoded):#x}")
    raw = bytearray(0x400)
    for index, value in enumerate(decoded):
        raw[0x3FF - index] = encode_byte(value, index, correction)
    return bytes(raw)


def decode_block(raw: bytes, correction: int) -> bytes:
    if len(raw) != 0x400:
        raise BuildError(f"reverse codec requires exactly 0x400 bytes, got {len(raw):#x}")
    decoded = bytearray(0x400)
    for index in range(0x400):
        decoded[index] = decode_byte(raw[0x3FF - index], index, correction)
    return bytes(decoded)
