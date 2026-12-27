#!/usr/bin/env python3
"""Генератор тестовых матриц A и B размера n x n.

Формат файла: первая строка — n, далее n строк A, далее n строк B.
Usage: python3 generate_data.py <n> <output_file>
"""
import sys
import numpy as np


def main():
    n = int(sys.argv[1])
    out = sys.argv[2]
    rng = np.random.default_rng(42)
    A = rng.standard_normal((n, n))
    B = rng.standard_normal((n, n))
    with open(out, "w") as f:
        f.write(f"{n}\n")
        for row in A:
            f.write(" ".join(f"{x:.17g}" for x in row) + "\n")
        for row in B:
            f.write(" ".join(f"{x:.17g}" for x in row) + "\n")
    print(f"Generated {out}: n={n}")


if __name__ == "__main__":
    main()