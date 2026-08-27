#!/bin/bash
# Baja transparencias, ejercicios y ejemplos del Modern C++ de Bonn 2020.
# Todo va a .gitignore: es material de otro y se rebaja cuando haga falta.

set -e
cd "$(dirname "$0")"
BASE="https://www.ipb.uni-bonn.de/html/teaching/modern-cpp"

mkdir -p slides homeworks ejemplos

echo "== Transparencias =="
for i in 0 1 2 3 4 5 6 7 8 9; do
    curl -fsSL -o "slides/lecture_$i.pdf" "$BASE/slides/lecture_$i.pdf" \
        && echo "  lecture_$i.pdf" || echo "  !! falló lecture_$i.pdf"
done
curl -fsSL -o "slides/bow.pdf" "$BASE/slides/bow.pdf" \
    && echo "  bow.pdf" || echo "  !! falló bow.pdf"

echo "== Ejercicios =="
for i in 1 2 3 4 5 6 7 8 9; do
    curl -fsSL -o "homeworks/homework_$i.pdf" "$BASE/homeworks/homework_$i.pdf" \
        && echo "  homework_$i.pdf" || echo "  !! falló homework_$i.pdf"
    curl -fsSL -o "homeworks/homework_$i.zip" "$BASE/homeworks/homework_$i.zip" \
        && echo "  homework_$i.zip" || echo "  !! falló homework_$i.zip"
done

echo "== Código de ejemplo =="
for f in stl_algorithms.zip lecture_7.zip lecture_8.zip; do
    curl -fsSL -o "ejemplos/$f" "$BASE/slides/$f" \
        && echo "  $f" || echo "  !! falló $f"
done

echo
echo "Listo. slides/ homeworks/ ejemplos/"
