# DoXor

XOR tool for the terminal. Give each input in any format and pick the output format you want.

**Status:** work in progress. The format converters are done, the XOR engine and CLI are next.

## Supported formats

| Format  | Example input       | Notes                                   |
| ------- | ------------------- | --------------------------------------- |
| `ascii` | `key123`            | Text is read as UTF-8.                  |
| `hex`   | `6b6579`            | Spaces and a leading `0x` are allowed.  |
| `int`   | `1337`              | Also `0x`, `0b`, `0o`. No negatives.    |
| `bin`   | `01101011 01100101` | Number of bits must be a multiple of 8. |
| `b64`   | `a2V5MTIz`          | Standard alphabet, padding optional.    |

## Development

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -e ".[dev]"
    pytest
