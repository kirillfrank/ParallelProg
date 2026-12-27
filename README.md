# Параллельное программирование — лабораторные работы

**Автор:** Франк Кирилл, 6213-100503D  
**Дисциплина:** Параллельное программирование

## Список работ

- [lab1](lab1/) — Лабораторная работа №1. Скалярное произведение векторов (последовательная версия, C++)
- [lab2](lab2/) — Лабораторная работа №2. Параллельное программирование OpenMP
- [lab3](lab3/) — Лабораторная работа №3. Матричное умножение (MPI, суперкомпьютер «Сергей Королёв»)
- [lab4](lab4/) — Лабораторная работа №4. Матричное умножение (CUDA, GPU, тайлинг и конфигурации блоков)
- [lab5](lab5/) — Лабораторная работа №5. Итеративный `sqrt` (ISPC, AVX2 SIMD + ISPC tasks, CS149 Program 4)

## Стек технологий

- **C++17 / Python 3** — обвязка, генерация данных, верификация, графики
- **OpenMP** — многопоточность на общей памяти (лаба 2)
- **MPI** — распределённая память, кластер (лаба 3)
- **CUDA** — GPU, shared memory, конфигурации блоков (лаба 4)
- **ISPC** — SIMD (AVX2) + задачи на многоядерном CPU (лаба 5)

## Структура репозитория

```text
.
├── .gitignore
├── README.md
├── lab1/                 # скалярное произведение (baseline)
├── lab2/                 # OpenMP
├── lab3/                 # MPI matrix multiplication
│   ├── mpi_matmul.cpp
│   ├── generate_data.py
│   ├── verify.py
│   ├── run_benchmark.sh
│   ├── plot.py
│   ├── Makefile
│   ├── result_table.txt
│   ├── results.md
│   ├── REPORT.md
│   └── *.png
├── lab4/                 # CUDA matrix multiplication
│   ├── matmul_cuda.cu
│   ├── generate_data.py
│   ├── verify.py
│   ├── run_benchmark.sh
│   ├── plot.py
│   ├── Makefile
│   ├── result_table.txt
│   ├── results.md
│   ├── REPORT.md
│   └── *.png
└── lab5/                 # ISPC iterative sqrt (CS149 Program 4)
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
    ├── REPORT.md
    └── *.png
