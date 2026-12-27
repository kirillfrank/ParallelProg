// Лабораторная работа №3. Матричное умножение (MPI)
//
// Дисциплина: Параллельное программирование
// Автор: Франк Кирилл, 6213-100503D
// Дата: 14.09.2026
//
// Модификация программы из л/р №1: вместо одного скалярного
// произведения длины n вычисляется n^2 скалярных произведений
// (каждая строка A x каждый столбец B), что даёт O(n^3).
// Параллелизация — по строкам матриц B и C (row-block decomposition).

#include <mpi.h>
#include <iostream>
#include <fstream>
#include <vector>
#include <cstdlib>
#include <string>
#include <algorithm>

using Matrix = std::vector<double>;

// ---------- Чтение двух матриц из файла ----------
// Формат: первая строка — n,
// далее n строк по n чисел — матрица A,
// далее n строк по n чисел — матрица B.
void read_input(const std::string& filename, int& n, Matrix& A, Matrix& B) {
    std::ifstream in(filename);
    if (!in) {
        std::cerr << "Cannot open: " << filename << "\n";
        std::exit(1);
    }
    in >> n;
    A.resize(static_cast<size_t>(n) * n);
    B.resize(static_cast<size_t>(n) * n);
    for (size_t i = 0; i < A.size(); ++i) in >> A[i];
    for (size_t i = 0; i < B.size(); ++i) in >> B[i];
}

int main(int argc, char** argv) {
    MPI_Init(&argc, &argv);

    int rank, size;
    MPI_Comm_rank(MPI_COMM_WORLD, &rank);
    MPI_Comm_size(MPI_COMM_WORLD, &size);

    if (argc < 3) {
        if (rank == 0) {
            std::cerr << "Usage: " << argv[0]
                << " <input_file> <output_file>\n";
        }
        MPI_Finalize();
        return 1;
    }

    int n = 0;
    Matrix A, B, C;

    // Rank 0 читает обе матрицы, остальные получают A и n через Bcast
    if (rank == 0) {
        read_input(argv[1], n, A, B);
        C.resize(static_cast<size_t>(n) * n);
    }

    MPI_Bcast(&n, 1, MPI_INT, 0, MPI_COMM_WORLD);

    if (rank != 0) {
        A.resize(static_cast<size_t>(n) * n);
    }
    MPI_Bcast(A.data(), n * n, MPI_DOUBLE, 0, MPI_COMM_WORLD);

    // ---------- Декомпозиция по строкам B и C ----------
    // Матрица A реплицируется на все процессы (Bcast),
    // матрица B распределяется по строкам (Scatterv),
    // каждый процесс считает свою полосу строк C,
    // результат собирается на rank 0 (Gatherv).
    const int rows_per_proc = n / size;
    const int remainder = n % size;

    const int my_rows = rows_per_proc + (rank < remainder ? 1 : 0);
    const int my_start = rank * rows_per_proc + std::min(rank, remainder);

    std::vector<int> counts(size), displs(size);
    for (int r = 0; r < size; ++r) {
        const int r_rows = rows_per_proc + (r < remainder ? 1 : 0);
        const int r_start = r * rows_per_proc + std::min(r, remainder);
        counts[r] = r_rows * n;
        displs[r] = r_start * n;
    }

    Matrix B_local(static_cast<size_t>(my_rows) * n);
    Matrix C_local(static_cast<size_t>(my_rows) * n, 0.0);

    MPI_Scatterv(B.data(), counts.data(), displs.data(), MPI_DOUBLE,
        B_local.data(), my_rows * n, MPI_DOUBLE,
        0, MPI_COMM_WORLD);

    // ---------- Замер времени: только вычисление ----------
    MPI_Barrier(MPI_COMM_WORLD);
    const double t0 = MPI_Wtime();

    // C_local = A[my_start .. my_start+my_rows) * B_local
    // Порядок циклов i-k-j: B_local читается построчно (кэш-дружелюбно)
    for (int i = 0; i < my_rows; ++i) {
        const size_t row_offset = static_cast<size_t>(my_start + i) * n;
        double* c_row = &C_local[static_cast<size_t>(i) * n];
        for (int k = 0; k < n; ++k) {
            const double a_ik = A[row_offset + k];
            const double* b_row = &B_local[static_cast<size_t>(k) * n];
            for (int j = 0; j < n; ++j) {
                c_row[j] += a_ik * b_row[j];
            }
        }
    }

    MPI_Barrier(MPI_COMM_WORLD);
    const double t1 = MPI_Wtime();

    MPI_Gatherv(C_local.data(), my_rows * n, MPI_DOUBLE,
        C.data(), counts.data(), displs.data(), MPI_DOUBLE,
        0, MPI_COMM_WORLD);

    if (rank == 0) {
        std::ofstream out(argv[2]);
        out.precision(17);
        for (int i = 0; i < n; ++i) {
            for (int j = 0; j < n; ++j) {
                out << C[static_cast<size_t>(i) * n + j];
                out << (j + 1 < n ? " " : "\n");
            }
        }
        const double ms = (t1 - t0) * 1000.0;
        std::cout << "Time: " << ms << " ms\n";
    }

    MPI_Finalize();
    return 0;
}