#!/usr/bin/env python3
"""Entry for make.fun bounty: Prediction: Solana's Lowest Price in the Next 24 Hours"""
import os

TEXT = "SOL 24h low: $58.20. Near $60 after a 30% monthly slide, a retest of the $58.50-58.70 zone looks likely before buyers step in; below $57.50 the range breaks toward $56."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
