# simple_secret_messages

A simple Python program that encodes and decodes messages using a Caesar cipher technique.

## How It Works

This program shifts each character in your message by a number you specify:
- **Encode**: Shifts characters forward by the specified number
- **Decode**: Shifts characters backward by the specified number

## Usage

1. Run the program: `python main.py`
2. Choose whether to `encode` or `decode`
3. Enter your message
4. Enter the shift number

## Example

```
encode or decode a message: encode
enter your message: hello
enter a number: 3
khoor
```

To decode:
```
encode or decode a message: decode
enter your message: khoor
enter a number: 3
hello
```

## Note

Remember the shift number you used to encode - you'll need the same number to decode your message!
