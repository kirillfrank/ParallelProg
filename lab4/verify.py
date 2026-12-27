#!/usr/bin/env python3
"""Верификация результата MPI-умножения через numpy.

Usage: python3 verify.py <input_file> <output_file>
"""
import sys
import numpy as np


def load_input(path):
    with open(path) as f:
        n = int(f.readline())
        A = np.array([list(map(float, f.readline().split())) for _ in range(n)])
        B = np.array([list(map(float, f.readline().split())) for _ in range(n)])
    return n, A, B


def main():
    inp, outp = sys.argv[1], sys.argv[2]
    n, A, B = load_input(inp)
    C = np.loadtxt(outp)
    ref = A @ B
    denom = np.max(np.abs(ref)) or 1.0
    err = np.max(np.abs(C - ref)) / denom
    print(f"n={n}")
    print(f"max_rel_err={err:.3e}")
    print("VERIFICATION: OK" if err < 1e-12 else "VERIFICATION: FAIL")


if __name__ == "__main__":
    main()