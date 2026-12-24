#!/bin/sh
# builds the programs and the energy tables for closer rotors (about half a minute, needs AVX-512)
set -e
F="-O3 -march=native -std=c++17 -ffast-math"
python3 tables.py tet 2 1 tet21.bin          # tetrahedra, rotors 2a apart, original auxiliary grid
python3 tables.py tet 1 2 tet12.bin          # tetrahedra, rotors on every site, auxiliary grid twice as fine
python3 tables.py cube 2 1 cube21.bin
g++ $F -o mirror mirror.cpp
g++ $F -mprefer-vector-width=512 -o simulate simulate.cpp
g++ $F -mprefer-vector-width=512 -fopenmp -o static static.cpp
g++ $F -mprefer-vector-width=512 -o lean lean.cpp
