import pytest
from doxor.core.codecs import ascii_decode, ascii_encode, hex_decode, hex_encode
from doxor.core.errors import CodecError

def test_ascii_decode_plain():
    assert ascii_decode("hi") == b"hi"


def test_ascii_decode_utf8():
    assert ascii_decode("é") == b"\xc3\xa9"


def test_ascii_decode_empty():
    assert ascii_decode("") == b""


def test_ascii_encode_printable():
    assert ascii_encode(b"hi") == "hi"


def test_ascii_encode_control_bytes():
    assert ascii_encode(b"\x08\n") == "\\x08\\x0a"


def test_ascii_encode_backslash():
    assert ascii_encode(b"a\\b") == "a\\\\b"


def test_ascii_encode_non_ascii_byte():
    assert ascii_encode(b"\xc3\xa9") == "\\xc3\\xa9"


def test_ascii_encode_blueprint_example():
    assert ascii_encode(bytes.fromhex("08170041465c")) == "\\x08\\x17\\x00AF\\\\"


def test_ascii_encode_empty():
    assert ascii_encode(b"") == ""

@pytest.mark.parametrize("text, expected", [
    ("00", b"\x00"),
    ("63727970746f", b"crypto"),
    ("63727970746F", b"crypto"),
    ("0x41", b"A"),
    ("0X41", b"A"),
    ("41 42", b"AB"),
    ("41\n42", b"AB"),
    ("", b""),
])
def test_hex_decode_valid(text, expected):
    assert hex_decode(text) == expected


@pytest.mark.parametrize("text", ["abc", "zz", "0x0x41", "4g"])
def test_hex_decode_invalid(text):
    with pytest.raises(CodecError):
        hex_decode(text)

def test_hex_encode_basic():
    assert hex_encode(b"crypto") == "63727970746f"


def test_hex_encode_keeps_leading_zero():
    assert hex_encode(b"\x00\x07") == "0007"


def test_hex_encode_empty():
    assert hex_encode(b"") == ""


def test_hex_round_trip():
    data = bytes(range(256))
    assert hex_decode(hex_encode(data)) == data
