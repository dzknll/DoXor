"""Convert between text and bytes. Every format goes through bytes."""

import base64
import re

from doxor.core.errors import CodecError


def ascii_decode(value: str) -> bytes:
    """Text to bytes (UTF-8)."""
    return value.encode("utf-8")


def ascii_encode(data: bytes) -> str:
    """Bytes to text that is safe to print in a terminal.

    Bytes 0x20-0x7e are printed as they are, a backslash is written twice,
    and any other byte is written as \\xNN.
    """
    result = []
    for b in data:
        if b == 0x5C:
            result.append("\\\\")
        elif 0x20 <= b <= 0x7E:
            result.append(chr(b))
        else:
            result.append(f"\\x{b:02x}")
    return "".join(result)

def hex_decode(value: str) -> bytes:
    """Hex text to bytes. Spaces are ignored and a leading 0x is allowed."""
    text = "".join(value.split())
    if text[:2].lower() == "0x":
        text = text[2:]
    if len(text) % 2:
        raise CodecError(f"hex: odd number of digits in '{value}'. Try '0{text}'.")
    try:
        return bytes.fromhex(text)
    except ValueError:
        raise CodecError(f"hex: invalid character in '{value}'.") from None
def hex_encode(data: bytes) -> str:
    """Bytes to lowercase hex text, no spaces."""
    return data.hex()

def int_decode(value: str) -> bytes:
    """Integer text to bytes (big-endian, smallest size).

    Plain digits are decimal. The prefixes 0x, 0b and 0o are also allowed.
    """
    text = value.strip().lower()
    if text.startswith("-"):
        raise CodecError(f"int: negative numbers are not supported ('{value}').")
    if re.fullmatch(r"[0-9]*\.[0-9]+", text):
        raise CodecError(f"int: decimal numbers are not supported ('{value}').")
    try:
        if re.fullmatch(r"0x[0-9a-f]+", text):
            number = int(text, 16)
        elif re.fullmatch(r"0b[01]+", text):
            number = int(text, 2)
        elif re.fullmatch(r"0o[0-7]+", text):
            number = int(text, 8)
        elif re.fullmatch(r"[0-9]+", text):
            number = int(text, 10)
        else:
            raise CodecError(
                f"int: '{value}' is not a whole number. "
                "Use digits, or a 0x, 0b or 0o prefix."
            )
    except ValueError:
        raise CodecError("int: number is too long to read as decimal. Use hex instead.") from None
    return number.to_bytes(max(1, (number.bit_length() + 7) // 8), "big")

def int_encode(data: bytes) -> str:
    """Bytes to a decimal number (big-endian). Leading zero bytes are lost."""
    try:
        return str(int.from_bytes(data, "big"))
    except ValueError:
        raise CodecError("int: number is too big to print. Use hex instead.") from None

def bin_decode(value: str) -> bytes:
    """Bit text to bytes. Spaces are ignored and a leading 0b is allowed."""
    text = "".join(value.split())
    if text[:2].lower() == "0b":
        text = text[2:]
    if any(c not in "01" for c in text):
        raise CodecError(f"bin: only 0 and 1 are allowed in '{value}'.")
    if len(text) % 8:
        raise CodecError(
            f"bin: number of bits must be a multiple of 8, got {len(text)} in '{value}'. "
            "Add zeros on the left."
        )
    return bytes(int(text[i:i + 8], 2) for i in range(0, len(text), 8))

def bin_encode(data: bytes) -> str:
    """Bytes to bits, 8 bits per byte, separated by spaces."""
    return " ".join(f"{b:08b}" for b in data)

def b64_decode(value: str) -> bytes:
    """Base64 text to bytes. Spaces and line breaks are ignored, padding is optional."""
    text = "".join(value.split())
    text += "=" * (-len(text) % 4)
    try:
        return base64.b64decode(text, validate=True)
    except ValueError:
        raise CodecError(
            f"b64: '{value}' is not valid base64. "
            "Only the standard alphabet is allowed: A-Z a-z 0-9 + /"
        ) from None

def b64_encode(data: bytes) -> str:
    """Bytes to standard base64 text, with = padding."""
    return base64.b64encode(data).decode("ascii")

DECODERS = {
    "ascii": ascii_decode,
    "hex": hex_decode,
    "int": int_decode,
    "bin": bin_decode,
    "b64": b64_decode,
}

ENCODERS = {
    "ascii": ascii_encode,
    "hex": hex_encode,
    "int": int_encode,
    "bin": bin_encode,
    "b64": b64_encode,
}

FORMATS = tuple(DECODERS)

def _pick(table: dict, fmt: str):
    try:
        return table[fmt.lower()]
    except KeyError:
        raise CodecError(f"unknown format '{fmt}'. Choose from: {', '.join(FORMATS)}.") from None


def decode(fmt: str, value: str) -> bytes:
    """Turn a value written in the given format into bytes."""
    return _pick(DECODERS, fmt)(value)


def encode(fmt: str, data: bytes) -> str:
    """Turn bytes into text in the given format."""
    return _pick(ENCODERS, fmt)(data)