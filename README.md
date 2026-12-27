# Лабораторная работа №3. Матричное умножение (MPI)

MPI-реализация умножения матриц C = A·B (row-block decomposition).

## Сборка
make

## Быстрый старт
python3 generate_data.py 800 input_800.txt
mpirun --oversubscribe -np 4 ./mpi_matmul input_800.txt output_800_4.txt
python3 verify.py input_800.txt output_800_4.txt

## Полный эксперимент
bash run_benchmark.sh
python3 plot.py

## Требования
- MPI (OpenMPI / MPICH), `mpicxx`
- Python 3.10+, `numpy`, `matplotlib`

## Структура
lab3/
├── mpi_matmul.cpp
├── generate_data.py
├── verify.py
├── run_benchmark.sh
├── plot.py
├── Makefile
├── result_table.txt
├── README.md
└── REPORT.md