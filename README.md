# visual-localization

Percepción y visión por computador, desde los fundamentos.

**[`BIBLIOTECA.md`](BIBLIOTECA.md)** — el plan y todo el material.

**[`METODO.md`](METODO.md)** — cómo se aborda cada sprint de aprendizaje:
procedencia, proceso de 12 pasos, escalera de ayuda de la IA, criterio de
que algo se ha aprendido de verdad.

## Estructura

Una carpeta por asignatura. Dentro, **el material y mi trabajo juntos**.

```
cpp/                    ← donde vivo ahora
├── LEER.md             qué vídeo con qué transparencia
├── CONSULTAR.md        chuleta de sintaxis
├── videos/ slides/ homeworks/ ejemplos/
└── lecciones/00/ 01/ …    ← mi trabajo

mates/                  ← desde la semana 2
├── FORMULAS.md
└── bloques/1/ 2/ …

percepcion/             ← meses vista
└── basics-block/ photogrammetry/ slam/
```

Una carpeta por **lección**, no por día. Si una lección lleva dos días,
sigo en la misma.

## El ciclo de cada lección

1. **Veo el vídeo.** Sin escribir nada. Solo preguntas sueltas si surgen.
2. **Cierro vídeo y transparencias.** Escribo las notas de memoria y el
   código.
3. **Compilo:**
   `g++ -Wall -Wextra -fsanitize=address,undefined -g main.cpp -o main && ./main`
4. **Abro el PDF y comparo.** Lo que se me olvidó es lo que hay que
   repasar.
5. **Cinco líneas de registro.** No una página.

Anotar sobre el PDF se siente como estudiar y no lo es: subrayo la frase
de otro y luego la reconozco, pero no la puedo reproducir.

## Las dos reglas

**El papel va antes que el código.** Derivo a mano; el código verifica.

**La IA no escribe mi primer intento.** Lo intento, compila o revienta, y
*después* pregunto por qué. Es la regla que impide que `aria-core` vuelva
a pasar.

## Empezar

```
cd cpp && cat LEER.md
```
