#!/bin/bash
# Baja el zip con los ejercicios de todos los cursos de StachnissLab.
# Va a .gitignore: es material de otro.

set -e
cd "$(dirname "$0")"

mkdir -p ejercicios
URL="https://www.ipb.uni-bonn.de/html/teaching/exercises-2020/2020-stachnisslab-all-exercises.zip"

echo "== Ejercicios de todos los cursos =="
curl -fsSL -o "ejercicios/all-exercises.zip" "$URL" \
    && echo "  all-exercises.zip" || { echo "  !! falló la descarga"; exit 1; }

cd ejercicios && unzip -q -o all-exercises.zip && echo "  descomprimido"

echo
echo "Listo. ejercicios/"
