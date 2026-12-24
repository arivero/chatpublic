#!/bin/sh
# builds the simulation programs and the tables of the cube energy (24 points; "sh build.sh 256" uses all of them)
set -e
F="-O3 -march=native -std=c++17"
python3 tables.py ${1:-24}
g++ $F -o model1 model1.cpp
g++ $F -ffast-math -o mixed mixed.cpp
g++ $F -ffast-math -mprefer-vector-width=512 -o model2 model2.cpp
g++ $F -ffast-math -mprefer-vector-width=512 -fopenmp -o classical classical.cpp
g++ $F -ffast-math -mprefer-vector-width=512 -fopenmp -o loose loose.cpp
g++ $F -DNC=4 -o model1_s3 model1.cpp
g++ $F -ffast-math -mprefer-vector-width=512 -o floors floors.cpp
g++ $F -ffast-math -mprefer-vector-width=512 -fopenmp -o floors_classical floors_classical.cpp
g++ $F -ffast-math -mprefer-vector-width=512 -o weak_lean weak_lean.cpp
