# Table Message Decoder

A Python tool that decodes secret messages from table-formatted documents containing coordinates and characters.

## Description

This program reads a .docx file with a table containing x-coordinates, characters, and y-coordinates, then arranges them into a grid to reveal a hidden message.

## Files

- `decoder.py` - Main decoding script
- `example_table.docx` - Sample input document with 356 coordinate entries
- `decoded_message.txt` - Example output file

## Installation

Install the required dependency:
```bash
pip install python-docx
```

## Usage

Run the decoder:
```bash
python decoder.py
```

Or use it in your own code:
```python
from decoder import decode_secret_message

decode_secret_message("example_table.docx", "decoded_message.txt")
```

## Input Format

Your .docx file should contain a table with three columns:

| x-coordinate | Character | y-coordinate |
|--------------|-----------|--------------|
| 48           | ░         | 3            |
| 42           | █         | 6            |
| 55           | █         | 0            |

The decoder supports any Unicode characters and arbitrary grid sizes.

## Example

Given the table in `example_table.docx`, the decoder outputs:
```
████████░       ███████░    ████████░   ████████░   ██████░    ██░     ██░     ██░     ██░
██░     ██░   ███░    ██░ ███░     ███░ ██░     ██░   ██░     ████░   ████░    ██░     ██░
██░      ██░ ███░         ██░       ██░ ██░     ██░   ██░     ██░██░ ██░██░    ██░     ██░
██░      ██░ ██░          ██░       ██░ ████████░     ██░    ███░ ██░██░ ██░   ██████████░
██░      ██░ ███░         ██░       ██░ ██░     ██░   ██░    ██░  █████░ ███░  ██░     ██░
██░     ██░   ███░    ██░ ███░     ███░ ██░     ██░   ██░   ███░   ███░   ██░  ██░     ██░
████████░       ███████░    ████████░   ████████░   ██████░ ██░           ███░ ██░     ██░
```

The decoded message is printed to the console and saved to the specified output file.

## Requirements

- Python 3.6+
- python-docx
