import doxor


def test_public_api():
    assert doxor.decode("hex", "41") == b"A"
    assert doxor.encode("ascii", b"A") == "A"
    assert "b64" in doxor.FORMATS