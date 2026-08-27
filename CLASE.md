# Cómo trabajo cada lección

Una carpeta por lección, en la raíz: `leccion-00/`, `leccion-01/`...

```
leccion-NN/
├── NOTAS.md    lo que entendí, de memoria
├── main.cpp    el código que escribo yo
└── ...         lo que haga falta
```

**No una carpeta por día.** Una por lección. Si una lección me lleva dos
días, sigo en la misma carpeta.

## El ciclo

1. **Veo el vídeo.** Sin escribir nada. Solo preguntas sueltas si surgen.
2. **Cierro vídeo y PDF.** Escribo las notas de memoria y el código.
3. **Compilo:**
   `g++ -Wall -Wextra -fsanitize=address,undefined -g main.cpp -o main && ./main`
4. **Abro el PDF y comparo.** Lo que se me olvidó, lo añado — y sé que
   eso hay que repasarlo.
5. **Cinco líneas de registro.** No una página.

## Los ejercicios del curso

Los nueve enunciados están en `cpp-bonn/homeworks/`. Hago el **2, 3, 6 y
8**. Cuando toque uno, lo descomprimo dentro de la carpeta de su lección.

## Los binarios no van a git

`main`, `main_sin` y los `.dSYM` están en `.gitignore`. Lo que se
commitea son las notas y el código fuente.
