"""Convert between text and bytes. Every format goes through bytes."""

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
