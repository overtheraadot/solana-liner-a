# Finality Before Your Coffee Cools

Entry for **The Solana One-Liner Open** (make.fun), account A — overtheraa.

## The line

> Solana settles a payment before your coffee cools — money moving at the speed of a text.

Character count: **88** (within the 1–200 character gate, single line).

## How to run

```sh
python3 main.py
```

This writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`),
creating the directory if needed. Python 3.13, standard library only —
deterministic, no network, no model calls. The program self-checks the gate
(non-empty, at most 200 characters, single line, valid UTF-8) before writing.
