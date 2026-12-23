"""Exceptions used by DoXor."""


class DoXorError(Exception):
    """Base class for all DoXor errors."""


class CodecError(DoXorError):
    """A value is not valid for the chosen format."""


class LengthError(DoXorError):
    """Operand lengths are not allowed (strict mode, empty operand)."""


class UsageError(DoXorError):
    """Wrong combination of arguments (for example fewer than 2 operands)."""
