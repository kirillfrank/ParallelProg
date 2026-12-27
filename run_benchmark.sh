#!/usr/bin/env bash
# Серия экспериментов: n x p.
# Формат вывода совпадает с result_table.txt:
#   --- Size: <n>, Processes: <p> ---
#   Time: <ms> ms
set -e

SIZES=(200 400 800 1200 1600 2000)
PROCS=(1 2 4 8)

# На «Сергее Королёве»: p=8 — это 2 узла x 4 ядра.
# Локально на одном узле с 4 ядрами нужен --oversubscribe.
MPIRUN_FLAGS="--oversubscribe"

for n in "${SIZES[@]}"; do
    if [ ! -f "input_${n}.txt" ]; then
        python3 generate_data.py "$n" "input_${n}.txt"
    fi
    for p in "${PROCS[@]}"; do
        echo "--- Size: ${n}, Processes: ${p} ---"
        mpirun ${MPIRUN_FLAGS} -np "${p}" ./mpi_matmul \
            "input_${n}.txt" "output_${n}_${p}.txt"
        python3 verify.py "input_${n}.txt" "output_${n}_${p}.txt"
    done
done