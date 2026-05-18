#!/usr/bin/env python3
"""motivate-me: print a random motivational quote.

If a local ``quotes.txt`` file exists in the same directory, quotes are loaded
from it (one per line). Otherwise a built‑in list of quotes is used.
"""
import pathlib
import random
import sys

# Path to the optional quotes file
QUOTES_FILE = pathlib.Path(__file__).with_name("quotes.txt")

# Fallback built‑in quotes
BUILT_IN_QUOTES = [
    "The only way to do great work is to love what you do. – Steve Jobs",
    "Believe you can and you're halfway there. – Theodore Roosevelt",
    "Success is not final, failure is not fatal: it is the courage to continue that counts. – Winston Churchill",
    "Don’t watch the clock; do what it does. Keep going. – Sam Levenson",
    "The future belongs to those who believe in the beauty of their dreams. – Eleanor Roosevelt",
]

def load_quotes():
    """Return a list of quotes.

    Prefer loading from ``quotes.txt`` if the file exists and is readable.
    """
    if QUOTES_FILE.is_file():
        try:
            with QUOTES_FILE.open(encoding="utf-8") as f:
                lines = [line.strip() for line in f if line.strip()]
                if lines:
                    return lines
        except Exception as e:
            # Gracefully degrade to built‑in quotes on any error.
            print(f"[motivate-me] Warning: could not read {QUOTES_FILE}: {e}", file=sys.stderr)
    return BUILT_IN_QUOTES

def main():
    quotes = load_quotes()
    quote = random.choice(quotes)
    print(quote)

if __name__ == "__main__":
    main()
