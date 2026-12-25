# DoXor

A CLI tool for XOR operations with flexible input and output formats.

## Idea

Each input can use a different format. DoXor converts all inputs into bytes, performs XOR, then converts the result into the output format(s) selected by the user.

## Planned formats

- ASCII
- Hexadecimal
- Integer
- Binary
- Base64

## Planned features

- XOR two or more operands.
- Use different formats for each operand.
- Choose one or more output formats.
- Handle different operand lengths: `repeat`, `truncate`, `pad`, and `strict`.
- Interactive CLI wizard.
- Explain mode to show the XOR process.

## Project status

DoXor is under development. The initial project structure is in place, and codec implementation is the current focus.

## Intended use

DoXor is intended for learning, CTF practice, and command-line workflows.

It is not intended to provide secure, production-grade encryption.

## License

MIT
