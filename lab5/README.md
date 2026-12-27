# Лабораторная работа №5. Итеративный `sqrt` (ISPC, CS149 Program 4)

Вычисление `sqrt` методом Ньютона для 20 млн чисел с использованием
Intel SPMD Program Compiler (ISPC, SIMD AVX2 8-wide) и ISPC tasks
(многоядерность).

## Требования
- Компилятор `ispc` (v1.28+)
- `g++` с поддержкой AVX2
- Python 3.10+, `matplotlib`

## Сборка
make

## Быстрый старт
./sqrt random 20000000 16
./sqrt best   20000000 16
./sqrt worst  20000000 16

## Полный эксперимент
bash run_benchmark.sh
python3 plot.py

## Структура
lab5/
├── main.cpp
├── sqrt.ispc
├── sqrtSerial.cpp
├── common/
│   ├── CycleTimer.h
│   └── tasksys.cpp
├── Makefile
├── run_benchmark.sh
├── plot.py
├── result_table.txt
├── results.md
├── README.md
└── REPORT.md
