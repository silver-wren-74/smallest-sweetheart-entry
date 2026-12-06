# Smallest Sweetheart, Under 16 KB

[![Python 3.13](https://img.shields.io/badge/python-3.13-blue)](https://www.python.org/)
[![main.py — 869 bytes](https://img.shields.io/badge/main.py-869%20bytes-green)](main.py)
[![Public tests — 10/10](https://img.shields.io/badge/public%20tests-10%2F10-brightgreen)](https://github.com/silver-wren-74/smallest-sweetheart-entry)

One 869-byte Python 3.13 program that plays a warm, remembering companion.
It reads one conversation turn from `/input/<id>.in` and writes its reply to
`/output/<id>.out`: it greets the user by name, answers in a word from the
given mood's list, recalls the names from any earlier line the new message
brings up, never repeats its previous reply word for word, and remembers
every name the message gives.

- **10/10** public examples pass the kit's official 9-rule checker
  (`ex1`, `ex2`, `p01`–`p08`), plus **5/5** hand-built edge cases
  (planted repeat, accented names Élodie/Zoë, two-letter message,
  recall by number).
- **Compressed repository well under the 16,384-byte budget** — the
  tie-break is compressed size, so every byte was fought for.

Entry for the [make.fun](https://make.fun) competition
“Smallest Sweetheart, Under 16 KB”. License: MIT.
