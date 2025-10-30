# changeme_pass

CLI tool to generate strong passwords for `CHANGEME` placeholders in `.env` files.

## Features
- Replaces `=CHANGEME` with secure random passwords.
- Safe characters: letters, digits, `*`, `+`.
- Configurable length (default: 24).
- Preserves original file structure.

## Installation

```bash
pip install .
```

Installs globally as CLI: `changeme_pass`.

## Usage

```bash
changeme_pass [options]
```

### Options
- `-i, --input`: Input file (default: `.env.example`)
- `-o, --output`: Output file (default: `.env`)
- `-l, --length`: Password length (default: 24)

### Example

```bash
changeme_pass -i .env.example -o .env -l 32
```

Output:  
`✅ .env generated successfully with strong passwords!`

## File Structure

```
.
├── changeme_pass.py
└── setup.py
```

## Password Generation
Uses `secrets` module.  
Charset: `A-Za-z0-9*+`

## License
MIT