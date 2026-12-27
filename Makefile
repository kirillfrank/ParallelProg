CXX      = mpicxx
CXXFLAGS = -O2 -std=c++17 -Wall -Wextra

all: mpi_matmul

mpi_matmul: mpi_matmul.cpp
	$(CXX) $(CXXFLAGS) -o $@ $<

clean:
	rm -f mpi_matmul

.PHONY: all clean