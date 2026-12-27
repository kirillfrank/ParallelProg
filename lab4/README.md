# Лабораторная работа №4. Матричное умножение (CUDA)

CUDA-реализация умножения матриц `C = A·B` (`double`, `O(n³)`).
Сравниваются наивная версия (`naive`) и версия с тайлингом через shared memory
при разных конфигурациях блоков (`8×8`, `16×16`, `32×8`, `32×32`).

## Сборка
make

## Быстрый старт
python3 generate_data.py 800 input_800.txt
./matmul_cuda input_800.txt output_800.txt 16 16 tiled
python3 verify.py input_800.txt output_800.txt

## Полный эксперимент
bash run_benchmark.sh
python3 plot.py

## Требования
- CUDA Toolkit (`nvcc`), GPU с compute capability ≥ 7.0 (или поправить `-arch=sm_70`)
- Python 3.10+, `numpy`, `matplotlib`

## Структура
lab4/
├── matmul_cuda.cu
├── generate_data.py
├── verify.py
├── run_benchmark.sh
├── plot.py
├── Makefile
├── result_table.txt
├── results.md
├── README.md
└── REPORT.md
