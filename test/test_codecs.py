from doxor.core.codecs import ascii_decode


def test_ascii_decode_plain():
    assert ascii_decode("hi") == b"hi"


def test_ascii_decode_utf8():
    assert ascii_decode("é") == b"\xc3\xa9"


def test_ascii_decode_empty():
    assert ascii_decode("") == b""
