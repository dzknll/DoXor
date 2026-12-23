from doxor.core.errors import CodecError, DoXorError, LengthError, UsageError


def test_all_errors_share_one_base():
    for cls in (CodecError, LengthError, UsageError):
        assert issubclass(cls, DoXorError)

