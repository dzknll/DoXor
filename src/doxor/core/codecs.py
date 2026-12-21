"""Konversi antara teks dan bytes. Semua format lewat bytes."""


def ascii_decode(value: str) -> bytes:
    """Teks menjadi bytes (UTF-8)."""
    return value.encode("utf-8")


def ascii_encode(data: bytes) -> str:
    """Bytes menjadi teks yang aman dicetak di terminal.

    Byte 0x20-0x7e dicetak apa adanya, backslash ditulis dua kali,
    byte lain ditulis sebagai \\xNN.
    """
    hasil = []
    for b in data:
        if b == 0x5C:
            hasil.append("\\\\")
        elif 0x20 <= b <= 0x7E:
            hasil.append(chr(b))
        else:
            hasil.append(f"\\x{b:02x}")
    return "".join(hasil)
