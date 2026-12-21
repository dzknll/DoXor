"""Konversi antara teks dan bytes. Semua format lewat bytes."""


def ascii_decode(value: str) -> bytes:
    """Teks menjadi bytes (UTF-8)."""
    return value.encode("utf-8")
