#!/usr/bin/env bash

mkdir -p cpp/lecciones/01/task_2/build

g++ -c -I cpp/lecciones/01/task_2/include/ cpp/lecciones/01/task_2/src/sum.cpp -o cpp/lecciones/01/task_2/build/sum.o
g++ -c -I cpp/lecciones/01/task_2/include/ cpp/lecciones/01/task_2/src/subtract.cpp -o cpp/lecciones/01/task_2/build/subtract.o

ar rcs cpp/lecciones/01/task_2/build/libipb_arithmetic.a cpp/lecciones/01/task_2/build/sum.o cpp/lecciones/01/task_2/build/subtract.o

g++ -c -I cpp/lecciones/01/task_2/include/ cpp/lecciones/01/task_2/src/main.cpp -o cpp/lecciones/01/task_2/build/main.o

g++ cpp/lecciones/01/task_2/build/main.o cpp/lecciones/01/task_2/build/libipb_arithmetic.a -o cpp/lecciones/01/task_2/build/main

cp cpp/lecciones/01/task_2/build/main cpp/lecciones/01/task_2/results/bin/main
cp cpp/lecciones/01/task_2/build/libipb_arithmetic.a cpp/lecciones/01/task_2/results/lib/libipb_arithmetic.a
