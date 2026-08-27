#!/bin/bash
# Baja las 40 transparencias de Photogrammetry I & II (Bonn 2021/22).
# Van a .gitignore: material de Bonn.

set -e
cd "$(dirname "$0")"
BASE="https://www.ipb.uni-bonn.de/html/teaching/photo12-2021"

mkdir -p slides

PHO1=(
  "00-notes-2021" "01-intro" "02-camera"
  "03-img-histo-1-histograms" "04-img-histo-2-transformations"
  "05-binary-imgs" "06-local-op-part1" "07-local-op-part2"
  "08-geometric-trans" "09-matching-cc"
  "10-features-keypoints" "11-features-descriptors"
  "12-segmentation" "13-classification" "14-ensemble-classification"
  "15-neural-networks-part1" "16-neural-networks-part2"
  "17-neural-networks-part3-CNN"
  "18-math-basics" "19-homogeneous-coords" "20-camera-params"
  "21-DLT" "22-Zhang-calibration" "23-p3p"
)

PHO2=(
  "01-intro" "02-fundamentalmatrix" "03-epipolar-geometry"
  "04-fe-direct" "05-iterative-ro" "06-ransac" "07-triangulation"
  "08-absolute-orient" "09-BA-part1" "10-BA-part2" "11-orthophoto"
  "12-bag-of-visual-words" "13-bayes-filter-short" "14-ekf"
  "15-slam-intro" "16-ekf-slam"
)

echo "== Photogrammetry I =="
for n in "${PHO1[@]}"; do
    f="2021-pho1-$n.pptx.pdf"
    curl -fsSL -o "slides/pho1-$n.pdf" "$BASE/$f" \
        && echo "  pho1-$n" || echo "  !! falló pho1-$n"
done

echo "== Photogrammetry II =="
for n in "${PHO2[@]}"; do
    f="2021-pho2-$n.pptx.pdf"
    curl -fsSL -o "slides/pho2-$n.pdf" "$BASE/$f" \
        && echo "  pho2-$n" || echo "  !! falló pho2-$n"
done

echo
echo "Listo. slides/ — $(ls slides | wc -l | tr -d ' ') ficheros"
