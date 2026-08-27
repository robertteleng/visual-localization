# Lecture 10 — Bag of Visual Words & Project Instruction
*(vídeo `10_Bag of Visual Words & Project Instruction (Cyrill Stachniss, 2020).mp4` ·
`bow.pdf`, 73 páginas)*

[← Índice](../apuntes.md)

**Lección impartida por Cyrill Stachniss** (no Vizzo, que dio el resto del curso de C++) —
cierra el curso conectando todo el trabajo de C++ con el **proyecto final**: implementar un
sistema de reconocimiento de lugares (*place recognition*) con Bag of Visual Words. Esta
lección es teoría de visión por computador/ML, no C++ — el "qué" y el "por qué" que el proyecto
final pide *implementar* en C++.

### Qué es y para qué sirve

Bag of Visual Words (BoVW) es una técnica para **encontrar imágenes similares en una base de
datos**, o comparar imágenes entre sí — el mismo problema que resuelve la búsqueda por imagen
de Google ("arrastra una imagen y te devuelvo imágenes parecidas"). Aplicaciones explícitas en
robótica/fotogrametría: reconstrucción 3D, detección de *loop closure* en SLAM, y **visual
place recognition** — usado como semilla inicial para sistemas de localización métrica.

Ventaja adicional destacada: da una **representación compacta** — no hace falta guardar la
imagen entera, basta un histograma de ocurrencias de características.

### Analogía con minería de texto — de dónde viene el nombre

La técnica proviene de la comunidad de *text mining*: dado un conjunto de documentos, se puede
inferir su contenido a partir de la frecuencia de ciertas palabras relevantes, y así encontrar
documentos similares o agruparlos. Ejemplo dado con el propio repositorio de papers del
laboratorio del profesor: un botón "buscar papers similares" que funciona contando ocurrencias
de palabras y comparando esas distribuciones entre documentos.

**Traducción a imágenes:** en vez de palabras de texto, se usan **parches/regiones locales de
la imagen** como "palabras visuales". Ejemplo dado con un retrato: la imagen se descompone en
pequeños parches (un ojo, una boca, un collar...); si un rasgo como "ojo" aparece dos veces
(porque una persona tiene dos ojos), ese "word" tiene un conteo de 2.

### El pipeline completo, en 4 pasos

1. **Extraer características** de cada imagen — SIFT es la elección estándar mencionada
   (`std::vector<cv::KeyPoint>` + descriptores, ya visto en el Tutorial 3 de OpenCV).
2. **Asignar cada característica a la palabra visual más cercana** del diccionario (o
   ignorarla si está demasiado lejos de todas — puede haber una distancia máxima permitida).
3. **Contar ocurrencias** por palabra visual → histograma. El orden de las palabras en el eje X
   del histograma **debe ser el mismo para todas las imágenes** — lo define el diccionario.
4. **Comparar histogramas** entre imágenes (no las imágenes en sí) para medir similitud.

**Propiedad clave del modelo, remarcada dos veces:** una vez calculado el histograma, **la
imagen original se puede olvidar por completo** — solo importan los conteos. Y **la disposición
espacial de las palabras no importa** — esto hace el método robusto a cambios de punto de vista
o rotación de cámara, siempre que el descriptor de la característica (SIFT) sea razonablemente
invariante a esos cambios.

### El diccionario (dictionary / codebook)

- Define **qué palabras están permitidas** — el eje X de todos los histogramas. Analogía dada:
  un diccionario de idioma define qué palabras son válidas en ese idioma; el diccionario visual
  define qué parches de imagen son "válidos" para la comparación.
- **Debe permanecer fijo** una vez calculado — no cambia entre imágenes ni entre consultas.
- **Se aprende de datos, de forma no supervisada** — sin etiquetas manuales; solo hace falta
  proporcionar imágenes de entrenamiento y el algoritmo lo resuelve solo.
- El dataset de entrenamiento debe ser representativo de la tarea real: para place recognition
  con cámara de coche en una ciudad concreta, el diccionario debería aprenderse con imágenes de
  ese mismo tipo de escenario, no con un dataset genérico y diverso.

### Cómo se aprende el diccionario — de descriptores a clusters

1. Extraer características (SIFT) de **todas** las imágenes del dataset de entrenamiento.
   Aproximación dada, verificada en audio: **~500 características SIFT por imagen** en
   promedio.
2. Cada descriptor SIFT es un **vector de 128 dimensiones** (verificado en audio: "this can be
   a 128 dimensional vector") — un punto en un espacio de alta dimensión.
3. **Agrupar** (clusterizar) los descriptores similares — descriptores cercanos en ese espacio
   de 128 dimensiones representan contenido visual parecido (p. ej. distribuciones de gradiente
   similares).
4. El **centroide de cada cluster se convierte en una palabra visual** del diccionario.

### K-Means — el algoritmo de clustering usado

**Por qué k-means y no otra cosa:** el profesor lo presenta como la elección estándar, sin
requisitos especiales — *"no tenemos ninguna necesidad especial aquí"*.

- **Objetivo:** particionar los datos en `k` clusters, encontrando los `k` centros que
  minimizan la suma de distancias al cuadrado entre cada punto y su centroide asignado.
- **Algoritmo** (iterativo, hasta convergencia):
  1. **Inicialización:** elegir `k` centroides arbitrarios (típicamente, `k` puntos de datos
     tomados al azar).
  2. **Paso de asignación:** cada punto se asigna al centroide más cercano.
  3. **Paso de recálculo:** cada centroide se recalcula como la media de los puntos que tiene
     asignados.
  4. Repetir 2-3 hasta que las asignaciones (o los centroides) dejen de cambiar.

  ![Ejemplo real de convergencia de K-Means en 9 pasos, con dos clusters en un espacio 2D (cortesía de Bishop)](img/bow-p31-kmeans-example.png)

**Advertencias explícitas para usar k-means en la práctica:**
- **La inicialización importa** — el resultado depende de dónde arrancan los centroides
  (solución iterativa, no directa).
- **Sensible a outliers** — puntos muy alejados pueden generar clusters diminutos e inútiles
  (una palabra visual = una sola característica, algo a evitar).
- **Solo converge a un mínimo local**, no al óptimo global.

**Aplicado a BoVW:** ~1 millón de descriptores de 128 dimensiones se reducen a, por ejemplo,
10.000 centroides — cada centroide es una palabra visual del diccionario. Cuando llega una
característica nueva (de una imagen a clasificar), se asigna a la palabra visual más cercana.

### El tamaño del diccionario — trade-off explícito

- **Demasiado pequeño:** muchas palabras se ignoran o se agrupan demasiadas cosas distintas
  bajo una sola palabra — poco expresivo.
- **Demasiado grande** (en el extremo, una palabra por característica): sobreajuste
  (*overfitting*) a imágenes específicas, se pierde toda capacidad de generalización, y el
  rendimiento se degrada.
- **Regla práctica dada:** con un dataset de unos pocos cientos de imágenes, empezar con
  `K = 1000`; con datasets mucho mayores, subir a 10.000, 20.000 o 30.000; para llegar a
  100.000 palabras hace falta un dataset realmente grande. **`K = 1000` es el punto de partida
  recomendado explícitamente para el proyecto del curso** (verificado en audio y en la slide de
  Hints).

### De histogramas a comparación de similitud

Con el diccionario fijo, toda imagen de la base de datos se reduce a un histograma. La tarea
de comparar imágenes se reduce a **comparar histogramas** (vectores de conteos).

**Opciones consideradas para medir distancia entre histogramas:**
- **Distancia euclídea** — sensible a la longitud (magnitud) de los vectores.
- **Ángulo entre vectores (distancia coseno)** — ignora la longitud, solo mira la dirección.
- **Divergencia de Kullback-Leibler (KLD)** — pensada para comparar distribuciones de
  probabilidad; descartada explícitamente una vez se introduce el reweighting TF-IDF, porque
  los histogramas reponderados **dejan de ser distribuciones de probabilidad normalizadas**.

### ¿Son todas las palabras igual de expresivas? — TF-IDF

**No.** Analogía directa con texto: la palabra "the" aparece en casi todos los documentos en
inglés y no ayuda a diferenciarlos — de la misma forma, una palabra visual que aparece en
*todas* las imágenes de la base de datos no aporta nada para decidir similitud.

**Ejemplo concreto dado con las 4 imágenes de muestra:** la palabra "verde" aparece en las 4
imágenes del ejemplo — verla en una imagen nueva no ayuda nada a decidir a cuál de las 4 se
parece más. Es, en la práctica, inútil para la comparación.

**TF-IDF (Term Frequency – Inverse Document Frequency)** reponderea cada bin del histograma:
```
t_id = (n_id / n_d) · log(N / n_i)
```
- `n_id`: nº de ocurrencias de la palabra `i` en la imagen `d`.
- `n_d`: nº total de ocurrencias de palabras en la imagen `d` (la suma de todo el histograma).
- `N`: nº total de imágenes en la base de datos.
- `n_i`: nº de imágenes de la base de datos en las que aparece la palabra `i`.
- **Primer factor** (`n_id / n_d`): term frequency — el histograma normalizado a una
  distribución de probabilidad.
- **Segundo factor** (`log(N / n_i)`): inverse document frequency — el peso real de
  reponderación.
  - Si una palabra aparece en **todas** las imágenes (`n_i = N`): `log(N/N) = log(1) = 0` → esa
    palabra queda **anulada por completo** en el histograma reponderado, sin importar cuántas
    veces aparezca.
  - Si una palabra aparece en **una sola** imagen (`n_i = 1`): obtiene el **peso máximo posible**
    (`log(N)`) — máximamente expresiva para diferenciar esa imagen del resto.

**Ejemplo numérico completo, verificado dato a dato contra el audio y las slides 45-46** (4
imágenes, 5 palabras visuales — azul, rojo/rosa, verde, amarillo, naranja):

| Imagen | `n_id` (histograma original) | `n_d` |
|---|---|---|
| Imagen 0 | 5, 2, 1, 0, 0 | 8 |
| Imagen 1 | 4, 0, 1, 1, 0 | 6 |
| Imagen 2 | 3, 1, 1, 0, 2 | 7 |
| Imagen 3 | 1, 2, 1, 0, 0 | 4 |

`n_i` (en cuántas de las 4 imágenes aparece cada palabra): azul=4, rojo=3, verde=4,
amarillo=1, naranja=1. Como azul y verde aparecen en las 4 imágenes (`n_i = N = 4`), su peso
TF-IDF se anula (`log(4/4) = 0`) en las cuatro imágenes — coincide exactamente con el resultado
mostrado en la slide 46, donde las columnas de azul y verde quedan en 0 en los cuatro
histogramas reponderados.

### Distancia coseno — la elección final para BoVW

```
cossim(x, y) = cos(θ) = (xᵀy) / (‖x‖ ‖y‖)
d_cos(x, y) = 1 − cossim(x, y)
```
- `cossim = 1` cuando los vectores apuntan en la misma dirección (idénticos, tras normalizar);
  `cossim = 0` cuando son ortogonales.
- **La distancia coseno usada en BoVW es `1 − cossim`** — así `0` significa "misma
  distribución" y `1` significa "completamente distintos" (para vectores en el primer
  cuadrante, que es siempre el caso al partir de histogramas de conteos no negativos).
- **Relación matemática con la distancia euclídea, demostrada paso a paso:** para vectores
  normalizados a longitud 1, `‖x−y‖² = 2 · d_cos(x, y)` — es decir, con vectores normalizados
  ambas métricas dan resultados proporcionales (factor 2), casi indistinguibles en la práctica.
  **Elección estándar del enfoque BoVW: distancia coseno sobre los histogramas reponderados con
  TF-IDF** — no euclídea, no KLD.

### Ejemplo completo — la matriz de similitud

Con las 4 imágenes de ejemplo (imagen 0 e imagen 3 son, por construcción, similares entre sí),
la matriz de distancia coseno **sin** TF-IDF da valores intermedios poco discriminativos (entre
0.15 y 0.4 aprox., ninguna pareja claramente similar salvo la diagonal). **Con** TF-IDF:

| | Img 0 | Img 1 | Img 2 | Img 3 |
|---|---|---|---|---|
| **Img 0** | 0 | 1 | 0.98 | **0** |
| **Img 1** | 1 | 0 | 1 | 1 |
| **Img 2** | 0.98 | 1 | 0 | 0.98 |
| **Img 3** | **0** | 1 | 0.98 | 0 |

Cifras verificadas exactamente contra audio y slides 53-55: la diagonal principal es 0 (una
imagen comparada consigo misma) — sanity check de que el pipeline funciona; **imagen 0 e
imagen 3 dan distancia 0 entre sí** (altamente similares, tal como se diseñó el ejemplo), y el
resto de pares dan distancias cercanas a 1 (muy distintas).

![Comparación real de las 4 métricas (euclídea/coseno × original/reponderada/normalizada), con matrices de calor codificadas por color — el bloque "Reweight Cosine Dist" es el que usa BoVW](img/bow-p59-distance-metrics-comparison.png)

**Conclusión explícita de la comparación:** TF-IDF sí ayuda de forma medible — sin él, ninguna
combinación de métrica separa bien las imágenes similares de las distintas; con él, tanto la
euclídea reponderada como la coseno reponderada dan resultados casi idénticos y claramente
discriminativos. La elección final de BoVW (coseno + TF-IDF) es la que mejor separa el par
similar (0-3) del resto.

### El flujo completo de una consulta de similitud

1. La base de datos almacena los histogramas **ya reponderados con TF-IDF** de todas sus
   imágenes.
2. Ante una imagen de consulta: extraer sus características (SIFT), asignarlas a palabras
   visuales del diccionario fijo, construir su histograma, y aplicar TF-IDF.
3. Calcular la distancia coseno entre ese histograma y los de toda la base de datos.
4. Devolver las `N` imágenes con menor distancia (más similares).

### El proyecto final — instrucciones explícitas

- **Tarea:** implementar un sistema de place recognition visual completo usando BoVW.
- **Entrada:** base de datos de imágenes + una o varias imágenes de consulta.
- **Salida:** las 10 imágenes más similares a la consulta (dato verificado: "the most similar
  10 images", coincide con "N=10" en el audio y "10" en la slide de Task Description).
- **Implementación: en C++.**

**Reglas del proyecto** (equipos de 2, verificado en audio y en la slide "Rules"):
1. Trabajo en **equipos de dos estudiantes**.
2. **Implementar todos los componentes uno mismo** — regla dura, sin excepciones salvo dos:
   - **Excepción 1:** usar OpenCV solo para cargar/mostrar imágenes y extraer características
     SIFT (no reimplementar SIFT desde cero).
   - **Excepción 2:** si las consultas de vecino más cercano son demasiado lentas, usar **FLANN**
     (Fast Approximate Nearest Neighbor Search, parte de OpenCV desde la versión 2.4) en vez de
     iterar a mano sobre todos los puntos.

**Nota explícita e importante sobre FLANN:** OpenCV en sí ya implementa Bag of Words completo
("se podría hacer con 3 líneas de código usando todas las funciones de OpenCV") — pero **esa no
es la intención del ejercicio**. El objetivo es implementarlo a mano para adquirir experiencia
real de código, salvo en esas dos excepciones concretas.

### Consejos prácticos para la implementación (slide "Hints")

- **Guardar los descriptores de características en ficheros binarios**, no en texto legible —
  el redondeo de floats al escribir/leer como texto corrompe los valores. (Coincide
  directamente con el contenido de Lecture 5 sobre serialización, y es el motivo real de
  Homework 5.)
- **Probar la implementación propia de k-means primero con ejemplos 2D diminutos** — depurar
  algo en un espacio de 128 dimensiones directamente es muy difícil; con datos de baja
  dimensión y pocos puntos es rápido y fácil de verificar visualmente.
- **k-means sin FLANN será lento** en un dataset grande — el cuello de botella es calcular
  repetidamente qué centroide es el más cercano a cada punto. FLANN acelera esto por un factor
  aproximado de 100-1000x, a cambio de ser **no determinista** (resultados distintos entre
  ejecuciones) — usar solo tras verificar que la lógica funciona en ejemplos pequeños y
  deterministas.
- **Tamaño de diccionario de partida: 1000.**
- **Para visualizar resultados, no escribir una GUI propia** — generar un fichero HTML simple
  (mostrando la imagen de consulta y las similares) y abrirlo con el navegador. Ahorra mucho
  tiempo de desarrollo frente a escribir una interfaz gráfica.

### El dataset proporcionado

Grabado por Luciano Spinello y el propio profesor, conduciendo por Freiburg — descargable desde
la URL dada en la slide 70. Contiene:
- `gps_info.txt` — información GPS con timestamps (el reloj usado no era perfecto, aviso
  explícito).
- `image-timestamps.txt` — timestamps de cada imagen.
- Imágenes numeradas (`imageCompressedCam0_00000000.png` ... `imageCompressedCam0_000NNNN.png`)
  — el número de cada imagen indexa la línea correspondiente en los ficheros de timestamps.

**Uso recomendado del GPS:** no para el algoritmo en sí, sino como **verificación automática**
de los resultados — si las 10 imágenes más similares devueltas por el sistema están a menos de
~50 metros (dato dado como ejemplo) de la imagen de consulta según el GPS, es una señal
razonable de que el sistema encontró el lugar correcto, sin tener que inspeccionar las imágenes
a mano una por una.

### ✅ Pasos siguientes (slide "Next Steps", literal del profesor)

1. Leer el Jupyter notebook de Olga Vysotska (autora de la mayoría de las ilustraciones de esta
   lección) — [github.com/ovysotska/in_simple_english/blob/master/bag_of_visual_words.ipynb](https://github.com/ovysotska/in_simple_english/blob/master/bag_of_visual_words.ipynb)
   — profundiza especialmente en el cálculo paso a paso del reponderado TF-IDF.
2. Leer el paper original: Sivic & Zisserman, *"Video Google: A Text Retrieval Approach to
   Object Matching in Videos"* (2003) —
   [robots.ox.ac.uk/~vgg/publications/papers/sivic03.pdf](http://www.robots.ox.ac.uk/~vgg/publications/papers/sivic03.pdf)
   — la publicación original que trajo la idea de bag-of-words de la comunidad de text mining a
   vídeo/imágenes.
3. Identificar los componentes clave a implementar.
4. Identificar dependencias, entradas y salidas entre esos componentes.
5. Crear un calendario y repartir tareas con el compañero de equipo.
6. Empezar.

Vídeo recomendado adicional (preparación, ya visto antes de la lección): *"5 Minutes with
Cyrill — Bag of Visual Words"*
([youtube.com/watch?v=a4cFONdc6nc](https://www.youtube.com/watch?v=a4cFONdc6nc)) — resumen de 5
minutos de toda la lección, pensado como repaso rápido antes o después de esta clase completa.

### Resumen (slide 66)

BoVW describe imágenes de forma compacta y permite calcular similitudes entre ellas, basándose
en un conjunto de palabras visuales; las imágenes se convierten en histogramas de ocurrencias;
TF-IDF aumenta la influencia de las palabras expresivas; la similitud se mide como similitud de
histogramas mediante distancia coseno.

**Verificación:** ✅ 6/6 cifras verificadas por grep (~500 características SIFT/imagen; vector
de 128 dimensiones; K=1000 como tamaño de diccionario de partida; matriz de similitud 0/1/0.98
coincidente con audio y slides; imágenes 0 y 3 similares por diseño; N=10 imágenes devueltas
por consulta) · cobertura: transcript completo (11.888 palabras) + 73/73 páginas de `bow.pdf` ·
`large-v3-turbo` (CUDA, NUC9). 2 imágenes embebidas (`img/bow-p31-kmeans-example.png`, ejemplo
real de convergencia de K-Means con datos de Bishop; `img/bow-p59-distance-metrics-comparison.png`,
matrices de calor con datos numéricos reales comparando métricas) — ambas contienen datos
genuinos no reproducibles fielmente en texto; se descartaron ~15 ilustraciones a mano
repetitivas (mismo diagrama conceptual evolucionando paso a paso) y las fotos de presentación
del profesor, todas ya cubiertas por el texto y las tablas de arriba.
