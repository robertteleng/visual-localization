#!/bin/bash
# Transparencias de Mobile Sensing and Robotics 2 (Bonn 2021).
# SLAM, ICP, graph-based SLAM, bundle adjustment, robust least squares.

set -e
cd "$(dirname "$0")"
mkdir -p slides

URL="https://www.ipb.uni-bonn.de/html/teaching/msr2-2021/msr2-2021-slides-pdf.zip"

echo "== MSR2 2021 · todas las transparencias =="
curl -fsSL -o "slides/msr2-slides.zip" "$URL" \
    && echo "  descargado" || { echo "  !! falló"; exit 1; }

cd slides && unzip -q -o msr2-slides.zip && echo "  descomprimido"
echo
echo "Listo. slides/ — $(ls | wc -l | tr -d ' ') ficheros"
