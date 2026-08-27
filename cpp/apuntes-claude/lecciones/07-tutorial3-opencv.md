# Tutorial 3 — OpenCV 4 en GNU Linux
*(vídeo `03t_Modern C++ Course OpenCV 4 C++ in GNU Linux (Tutorial 3, I. Vizzo, 2020).mp4`,
sin slides propias — demo en vivo)*

[← Índice](../apuntes.md)

Tutorial corto (el profesor lo limita explícitamente a ~10 minutos, frente a los ~40 min de una
explicación previa de Igor que enlaza como referencia adicional). Es la librería que se usará
en el **proyecto final** (place recognition con Bag of Visual Words) y en el **Homework 5**
(SIFT) — el hilo directo entre este curso de C++ y el vídeo final de Stachniss sobre visión por
computador.

### Encuadre: OpenCV no es una idea, es una herramienta

Mensaje explícito y repetido dos veces en el vídeo: *"no hay trasfondo teórico real en esta
librería"* — no se puede decir "sé OpenCV" en el sentido de dominar un concepto, solo "sé usar
OpenCV". Es middleware para facilitar visión por computador, nada más. Aplicado también a SIFT
más adelante: la idea (Scale-Invariant Feature Transform) es independiente de la librería —
OpenCV es solo una implementación entre varias posibles.

### Por qué OpenCV 4 y por qué C++ (no Python)

- **Versión 4** es la primera versión de OpenCV con soporte completo para compiladores C++11,
  y es una librería "mucho más al estilo C++" que las versiones anteriores (que eran más
  cercanas a C).
- El curso usa **menos del 1% de la librería completa**.
- Advertencia explícita: la mayoría de tutoriales de OpenCV hoy en día usan Python — asegurarse
  de que cualquier tutorial que se consulte sea de C++. Las ideas son las mismas (Python es
  solo un wrapper sobre las funciones reales de C++), pero la sintaxis cambia.

### Tipos propios de OpenCV — sin seguridad de tipos

Advertencia central del tutorial: OpenCV **confía en que el usuario use el tipo correcto** —
no hay comprobación de seguridad de tipos, por diseño, para poder ser rápida.

Patrón de nombrado: `CV_<bits><identificador><canales>`
```
CV_8UC3   →  CV = OpenCV · 8 = 8 bits · U = unsigned char · C3 = 3 canales
```
- Imagen RGB clásica: `CV_8UC3` (8 bits sin signo, 3 canales).
- Escala de grises equivalente: `CV_8UC1` (mismo tipo, 1 canal).

### `cv::Mat` — la clase central de la librería

Todo en OpenCV es, en el fondo, una matriz (`Mat`): imágenes, descriptores, etc.

```cpp
#include <opencv2/opencv.hpp>   // (mejor: incluir solo lo necesario en proyectos reales)

// Matriz 10x10 de ceros, 3 canales de 8 bits sin signo
cv::Mat image;
image = cv::Mat::zeros(10, 10, CV_8UC3);

// Alias de tipo para más legibilidad, ejemplo con floats
cv::Mat_<float> matf(10, 10);   // ya no hace falta especificar el tipo en el constructor
```
Métodos útiles: `.type()` (tipo de la matriz), `.rows`/`.cols` (dimensiones).

**⚠️ `cv::Mat` es, en la práctica, un shared pointer.** Cuando la librería se desarrolló, los
mecanismos modernos de gestión de memoria dinámica de C++ no existían todavía, así que OpenCV
implementó el suyo propio a mano. Consecuencia práctica: **asignar un `Mat` a otro NO copia los
datos** — ambas variables apuntan a la misma memoria. El profesor lo deja como aviso, prometido
profundizar en próximas lecciones (memoria dinámica).

### I/O de imágenes — tres funciones

```cpp
cv::Mat image = cv::imread("logo_opencv.png", cv::IMREAD_GRAYSCALE);
// o cv::IMREAD_UNCHANGED, cv::IMREAD_COLOR — son enteros internamente

if (image.empty()) {
  std::cerr << "image not found" << std::endl;
  return 1;
}

cv::imwrite("output.png", image);   // nota: hay un typo real en la slide del curso, imwrite no imread
```

**⚠️ PNG pierde información en imágenes de punto flotante** por compresión — usar **EXR** para
guardar imágenes con valores float sin pérdida. El profesor sugiere probarlo directamente:
guardar la misma imagen float como PNG y como EXR, y comparar.

**Mostrar una imagen en pantalla:**
```cpp
cv::namedWindow("window_name", cv::WINDOW_AUTOSIZE);
cv::imshow("window_name", image);
cv::waitKey(0);   // espera hasta que el usuario pulse una tecla
```

### ⚠️ Mezclar tipos es peligroso — sin red de seguridad

OpenCV interpreta los bytes crudos guardados dentro de un `cv::Mat` **según el tipo que el
usuario indique**, no según lo que realmente hay. Ejemplo dado: si hay 2 bytes almacenados y se
pide como "2 valores de 1 byte cada uno" da un resultado distinto que pedirlos como "1 valor de
2 bytes" — la información subyacente es la misma, pero la interpretación cambia por completo
según el tipo declarado, sin ningún aviso de error.

### SIFT (Scale-Invariant Feature Transform) — mención, no explicación

El profesor es explícito en que **no va a cubrir SIFT en este tutorial** por mantenerlo corto,
pero da el flujo de uso porque **se necesita para Homework 5 y el proyecto final**. Lo describe
como uno de los papers más citados de toda la visión por computador.

```cpp
// Detección de keypoints
auto detector = cv::SIFT::create();
std::vector<cv::KeyPoint> key_points;
detector->detect(input_image, key_points);

// Visualizar los keypoints sobre la imagen
cv::Mat image_with_key_points;
cv::drawKeypoints(input_image, key_points, image_with_key_points);

// Extracción de descriptores (mismo patrón, otro objeto)
auto extractor = cv::SIFT::create();
cv::Mat descriptors;
extractor->compute(input_image, key_points, descriptors);
```
El profesor admite que esta sintaxis (`create()` + puntero) *"no es la mejor sintaxis de
C++"*, pero se mantiene así por compatibilidad hacia atrás dentro de la propia librería
OpenCV.

### Integrar OpenCV en un proyecto con CMake

```cmake
cmake_minimum_required(VERSION 3.1)
project(opencv_example)

add_executable(main main.cpp)

find_package(OpenCV 4 REQUIRED)          # busca OpenCV 4+ en el sistema; falla el build si no está
include_directories(${OpenCV_INCLUDE_DIRS})
target_link_libraries(main ${OpenCV_LIBS})
```
Demostrado en vivo: primero un "hello world" sin OpenCV para confirmar que el build básico
funciona, luego se añade `find_package`. Al ejecutar `cmake ..`, el sistema confirma
explícitamente qué versión encontró: *"Found OpenCV en /usr/local, versión 4.3"* (mínimo
requerido: versión 4) — si hay un error aquí, es un problema de instalación, no del código.

### Ejemplo completo, leer y mostrar una imagen

```cpp
#include <opencv2/opencv.hpp>

int main() {
  cv::Mat image = cv::imread("lena.png", cv::IMREAD_GRAYSCALE);
  if (image.empty()) {
    std::cerr << "image not found" << std::endl;
    return 1;
  }

  std::string window_name = "Lena";
  cv::namedWindow(window_name);
  cv::imshow(window_name, image);
  cv::waitKey(0);
  return 0;
}
```
(`lena.png` es la imagen de referencia clásica de la comunidad de procesamiento de imágenes —
el profesor la usa sin más explicación, como estándar del campo.)

### ✅ Tarea

- Clonar el repositorio de ejemplo de OpenCV del curso (enlazado en la wiki/GitLab, README con
  instrucciones de instalación) y confirmar que compila en local **antes** de empezar Homework
  5 — contiene 3 apps de ejemplo: mostrar una imagen, calcular y mostrar SIFT (`sift_compute`,
  una pequeña librería de utilidad incluida en el repo de ejemplo), y una tercera no detallada
  en el audio.
- Para explicación más profunda de la librería (~40 min): vídeo de Igor referenciado por el
  profesor (URL no dictada en el audio de este tutorial).

**Verificación:** ✅ 2/2 cifras verificadas por grep (OpenCV versión 4 requerida / 4.3
encontrada en la demo; Homework 5 como destino explícito de SIFT) · cobertura: transcript
completo (4.092 palabras) · sin PDF de slides (tutorial solo en vídeo) · `large-v3-turbo`
(CUDA, NUC9). Sin imágenes: todo el contenido (comandos, código, mensajes de CMake) se
representa igual de bien en texto; no hay capturas ni gráficos con datos en este vídeo.
