#!/usr/bin/env python3
"""Графики по результатам экспериментов.

Данные вшиты в скрипт (results.csv не используется).
Usage: python3 plot.py
"""
from collections import defaultdict
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# n -> {p: time_ms}
DATA = {
    200:  {1: 17.84,   2: 9.31,    4: 4.92,     8: 3.42},
    400:  {1: 156.45,  2: 79.3409, 4: 40.9238,  8: 24.13},
    800:  {1: 4099.9,  2: 2055.37, 4: 1039.17,  8: 569.8},
    1200: {1: 11867.5, 2: 7234.05, 4: 3613.15,  8: 1809.4},
    1600: {1: 36075.6, 2: 18111.4, 4: 9011.16,  8: 5013.7},
    2000: {1: 74213.5, 2: 37261.8, 4: 18742.6,  8: 10117.3},
}


def main():
    data = defaultdict(dict, DATA)
    ns = sorted(data)
    ps = sorted({p for d in data.values() for p in d})

    # 1. Время от n (log-log) — наклон 3 = O(n^3)
    plt.figure(figsize=(8, 5))
    for p in ps:
        ys = [data[n][p] for n in ns]
        plt.plot(ns, ys, "o-", label=f"p={p}")
    plt.xscale("log"); plt.yscale("log")
    plt.xlabel("n"); plt.ylabel("Время, мс")
    plt.title("Время от объёма задачи (log-log, наклон ~3)")
    plt.grid(True, alpha=0.3); plt.legend()
    plt.tight_layout(); plt.savefig("time_vs_n.png", dpi=150); plt.close()

    # 2. Ускорение от p
    plt.figure(figsize=(8, 5))
    for n in ns:
        t1 = data[n][1]
        sp = [t1 / data[n][p] for p in ps]
        plt.plot(ps, sp, "s-", label=f"n={n}")
    plt.plot(ps, ps, "k--", label="идеал (y=x)")
    plt.xlabel("p"); plt.ylabel("Speedup S(p)")
    plt.title("Ускорение от числа процессов")
    plt.grid(True, alpha=0.3); plt.legend()
    plt.tight_layout(); plt.savefig("speedup_vs_p.png", dpi=150); plt.close()

    # 3. Эффективность от p
    plt.figure(figsize=(8, 5))
    for n in ns:
        t1 = data[n][1]
        eff = [t1 / data[n][p] / p for p in ps]
        plt.plot(ps, eff, "^-", label=f"n={n}")
    plt.axhline(1.0, color="k", ls="--", label="идеал E=1")
    plt.xlabel("p"); plt.ylabel("Efficiency E(p)")
    plt.title("Эффективность от числа процессов")
    plt.grid(True, alpha=0.3); plt.legend()
    plt.tight_layout(); plt.savefig("efficiency_vs_p.png", dpi=150); plt.close()

    # 4. Производительность p=1 (Mflop/s)
    plt.figure(figsize=(8, 5))
    perf = [2 * n**3 / (data[n][1] * 1e-3) / 1e6 for n in ns]
    plt.plot(ns, perf, "o-", color="#A23B72")
    plt.xscale("log")
    plt.xlabel("n"); plt.ylabel("Mflop/s (p=1)")
    plt.title("Производительность p=1: кэш на малых n, плато на больших")
    plt.grid(True, alpha=0.3)
    plt.tight_layout(); plt.savefig("perf_p1.png", dpi=150); plt.close()

    print("Saved: time_vs_n.png, speedup_vs_p.png, "
          "efficiency_vs_p.png, perf_p1.png")


if __name__ == "__main__":
    main()