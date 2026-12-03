#!/usr/bin/env python3
"""Entri 'Apakah semua air sama?' — menulis satu baris jawaban ke entry.txt."""

import os

ENTRY = "Tidak — semua air sama-sama H₂O, bedanya cuma nasib: yang satu dijual Rp50 ribu sebotol, yang satu bikin kamu ngantre di keran umum."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
