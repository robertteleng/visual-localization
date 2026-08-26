#!/bin/bash
# Numera los vídeos del curso de Bonn según su orden real.
#
#   ./ordenar-videos.sh "/ruta/a/la/carpeta"        ← simulación, no toca nada
#   ./ordenar-videos.sh "/ruta/a/la/carpeta" --go   ← renombra de verdad
#
# Saca el número de "Lecture N" del propio título. Los tutoriales van
# detrás de su lección con sufijo t.

DIR="${1:?Falta la carpeta. Pásala entre comillas.}"
GO="${2:-}"

cd "$DIR" || exit 1

echo "== $DIR =="
echo

n_ok=0
n_raro=0

for f in *.mp4 *.mkv *.webm *.m4v; do
    [ -e "$f" ] || continue
    case "$f" in [0-9][0-9]_*|[0-9][0-9]t_*) echo "  ya numerado · $f"; continue;; esac

    lec=$(echo "$f" | grep -oiE 'lecture[ _-]*([0-9]+)' | grep -oE '[0-9]+' | head -1)
    tut=$(echo "$f" | grep -oiE 'tutorial[ _-]*([0-9]+)' | grep -oE '[0-9]+' | head -1)
    pre=""

    if echo "$f" | grep -qi 'welcome'; then
        pre="000"                                   # va antes que todo
    elif [ -n "$lec" ]; then
        pre=$(printf "%02d" "$lec")
    elif [ -n "$tut" ]; then
        pre="$(printf "%02d" "$tut")t"              # tutorial detrás de su lección
    elif echo "$f" | grep -qi '5 minutes'; then
        pre="10a"                                   # los cortos, detrás del largo
    elif echo "$f" | grep -qi 'bag of visual words'; then
        pre="10"
    elif echo "$f" | grep -qiE 'you made it|thank you'; then
        pre="11"
    fi

    if [ -z "$pre" ]; then
        echo "  ?? sin número · $f"
        n_raro=$((n_raro+1))
        continue
    fi

    nuevo="${pre}_${f}"
    if [ "$GO" = "--go" ]; then
        mv -n -- "$f" "$nuevo" && echo "  → $nuevo"
    else
        echo "  → $nuevo"
    fi
    n_ok=$((n_ok+1))
done

echo
if [ "$GO" = "--go" ]; then
    echo "Renombrados: $n_ok"
else
    echo "Simulación. $n_ok se renombrarían, $n_raro sin número."
    echo "Si la lista tiene buena pinta, repite con --go al final."
fi
[ "$n_raro" -gt 0 ] && echo "Los marcados con ?? renómbralos a mano."

echo
echo "Orden correcto del curso:"
echo "  00 Hello World · 01 Build and Tools · 02 Core C++ · 03 Functions"
echo "  04 STL · 05 I/O y clases · 06 Modern C++ Classes · 07 OOP"
echo "  08 Memory Management ← tu meta · 09 Templates · 10 Bag of Visual Words"
