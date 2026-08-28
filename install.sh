#!/usr/bin/env bash

mkdir -p cpp/lecciones/01/task_2/install/include
mkdir -p cpp/lecciones/01/task_2/install/lib

cp cpp/lecciones/01/task_2/results/lib/libipb_arithmetic.a cpp/lecciones/01/task_2/install/lib/libipb_arithmetic.a

cp -r cpp/lecciones/01/task_2/include/. cpp/lecciones/01/task_2/install/include/
