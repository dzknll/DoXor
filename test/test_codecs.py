import pytest
from doxor.core.codecs import CodecError
from doxor.core.codecs import (
    DECODERS,
    ENCODERS,
    FORMATS,
    ascii_decode,
    ascii_encode,
    b64_decode,
    b64_encode,
    bin_decode,
    bin_encode,
    decode,
    encode,
    hex_decode,
    hex_encode,
    int_decode,
    int_encode,
)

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

@pytest.mark.parametrize("text, expected", [
    ("0", b"\x00"),
    ("1", b"\x01"),
    ("255", b"\xff"),
    ("256", b"\x01\x00"),
    ("1337", b"\x05\x39"),
    ("007", b"\x07"),
    (" 42 ", b"\x2a"),
    ("0x41", b"A"),
    ("0X41", b"A"),
    ("0b101", b"\x05"),
    ("0o17", b"\x0f"),
    ("18446744073709551616", b"\x01" + b"\x00" * 8),
])
def test_int_decode_valid(text, expected):
    assert int_decode(text) == expected


@pytest.mark.parametrize("text", ["", "abc", "12a", "0x", "0xzz", "0b102", "1_000"])
def test_int_decode_invalid(text):
    with pytest.raises(CodecError):
        int_decode(text)


def test_int_decode_rejects_negative():
    with pytest.raises(CodecError, match="negative"):
        int_decode("-1")


def test_int_decode_rejects_decimal_point():
    with pytest.raises(CodecError, match="decimal"):
        int_decode("3.14")


def test_int_decode_rejects_huge_decimal():
    with pytest.raises(CodecError, match="too long"):
        int_decode("9" * 5000)

@pytest.mark.parametrize("data, expected", [
    (b"\x00", "0"),
    (b"\x01", "1"),
    (b"\xff", "255"),
    (b"\x01\x00", "256"),
    (b"\x05\x39", "1337"),
    (b"\x00\x07", "7"),
    (b"", "0"),
])
def test_int_encode(data, expected):
    assert int_encode(data) == expected


def test_int_encode_too_big_to_print():
    with pytest.raises(CodecError, match="too big"):
        int_encode(b"\xff" * 2000)


@pytest.mark.parametrize("number", [0, 1, 255, 256, 65535, 2**64])
def test_int_round_trip(number):
    assert int_encode(int_decode(str(number))) == str(number)

@pytest.mark.parametrize("text, expected", [
    ("00000000", b"\x00"),
    ("11111111", b"\xff"),
    ("01100001", b"a"),
    ("01100001 01100010", b"ab"),
    ("0b01100001", b"a"),
    ("0B01100001", b"a"),
    ("0110 0001", b"a"),
    ("0110\n0001", b"a"),
    ("", b""),
])
def test_bin_decode_valid(text, expected):
    assert bin_decode(text) == expected


@pytest.mark.parametrize("text", ["0110", "011000010", "01100002", "abc", "0b0b01100001", "0b1"])
def test_bin_decode_invalid(text):
    with pytest.raises(CodecError):
        bin_decode(text)


def test_bin_decode_wrong_length_message():
    with pytest.raises(CodecError, match="multiple of 8"):
        bin_decode("0110")


def test_bin_decode_wrong_character_message():
    with pytest.raises(CodecError, match="only 0 and 1"):
        bin_decode("01100002")

@pytest.mark.parametrize("data, expected", [
    (b"\x00", "00000000"),
    (b"\xff", "11111111"),
    (b"a", "01100001"),
    (b"ab", "01100001 01100010"),
    (b"", ""),
])
def test_bin_encode(data, expected):
    assert bin_encode(data) == expected


def test_bin_encode_blueprint_example():
    data = bytes.fromhex("08170041465c")
    expected = "00001000 00010111 00000000 01000001 01000110 01011100"
    assert bin_encode(data) == expected


def test_bin_round_trip():
    data = bytes(range(256))
    assert bin_decode(bin_encode(data)) == data

@pytest.mark.parametrize("text, expected", [
    ("RG9Yb3I=", b"DoXor"),
    ("RG9Yb3I", b"DoXor"),
    ("QQ==", b"A"),
    ("QQ", b"A"),
    ("YWI=", b"ab"),
    ("Y3J5cHRv", b"crypto"),
    ("Y3J5\ncHRv", b"crypto"),
    ("Y3J5 cHRv", b"crypto"),
    ("+/+/", b"\xfb\xff\xbf"),
    ("CBcAQUZc", bytes.fromhex("08170041465c")),
    ("", b""),
])
def test_b64_decode_valid(text, expected):
    assert b64_decode(text) == expected


@pytest.mark.parametrize("text", ["R", "RG9Yb3I!", "RG=Yb3I=", "-_-_", "é", "Q==="])
def test_b64_decode_invalid(text):
    with pytest.raises(CodecError, match="base64"):
        b64_decode(text)
@pytest.mark.parametrize("data, expected", [
    (b"DoXor", "RG9Yb3I="),
    (b"crypto", "Y3J5cHRv"),
    (b"A", "QQ=="),
    (b"ab", "YWI="),
    (b"\xfb\xff\xbf", "+/+/"),
    (b"", ""),
])
def test_b64_encode(data, expected):
    assert b64_encode(data) == expected


def test_b64_encode_blueprint_example():
    assert b64_encode(bytes.fromhex("08170041465c")) == "CBcAQUZc"


@pytest.mark.parametrize("size", range(0, 10))
def test_b64_round_trip(size):
    data = bytes(range(size))
    assert b64_decode(b64_encode(data)) == data

def test_format_names():
    assert FORMATS == ("ascii", "hex", "int", "bin", "b64")
    assert set(DECODERS) == set(ENCODERS) == set(FORMATS)


@pytest.mark.parametrize("fmt, value", [
    ("ascii", "hi"),
    ("hex", "6869"),
    ("int", "26729"),
    ("bin", "01101000 01101001"),
    ("b64", "aGk="),
])

def test_decode_and_encode_by_name(fmt, value):
    assert decode(fmt, value) == b"hi"
    assert encode(fmt, b"hi") == value


def test_format_name_ignores_case():
    assert decode("HEX", "6869") == b"hi"


def test_unknown_format():
    with pytest.raises(CodecError, match="unknown format"):
        decode("rot13", "hi")
    with pytest.raises(CodecError, match="unknown format"):
        encode("rot13", b"hi")