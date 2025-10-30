#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import secrets
import string
import re
import argparse
import sys

def generate_env_password(length=24):
    """Generate a strong password safe for .env and shell."""
    safe_chars = string.ascii_letters + string.digits + "*+"
    return ''.join(secrets.choice(safe_chars) for _ in range(length))

def main():
    parser = argparse.ArgumentParser(
        description="Generate strong passwords for all CHANGEME placeholders in a .env file."
    )
    parser.add_argument(
        "-i", "--input", default=".env.example",
        help="Path to input .env file (default: .env.example)"
    )
    parser.add_argument(
        "-o", "--output", default=".env",
        help="Path to output .env file (default: .env)"
    )
    parser.add_argument(
        "-l", "--length", type=int, default=24,
        help="Length of generated passwords (default: 24)"
    )
    
    args = parser.parse_args()

    changeme_regex = re.compile(r"=(CHANGEME)\s*$")

    try:
        with open(args.input, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"❌ Input file '{args.input}' not found.", file=sys.stderr)
        sys.exit(1)

    new_lines = []
    for line in lines:
        if changeme_regex.search(line):
            key = line.split('=')[0].strip()
            new_password = generate_env_password(args.length)
            new_lines.append(f"{key}={new_password}\n")
        else:
            new_lines.append(line)

    with open(args.output, "w", encoding="utf-8") as f:
        f.writelines(new_lines)

    print(f"✅ {args.output} generated successfully with strong passwords!")

if __name__ == "__main__":
    main()
