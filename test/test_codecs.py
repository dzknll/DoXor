from doxor.core.codecs import ascii_decode, ascii_encode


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
