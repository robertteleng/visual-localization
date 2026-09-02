// Ejercicio: comprobar con código real el gotcha de la lección
// ("nunca comparar floats con =="). Sumar 0.1+0.2 con float y con
// double, comparar con == contra 0.3, imprimir los valores reales con
// muchos decimales, y comparar en su lugar con un margen (epsilon).
#include <cmath>
#include <iomanip>
#include <iostream>

int main() {
    float a_f = 0.1f + 0.2f;
    float b_f = 0.3f;

    double a_d = 0.1 + 0.2;
    double b_d = 0.3;

    std::cout << std::setprecision(20); // 20 dígitos, no los 6 por defecto: sin esto el redondeo real quedaría invisible al imprimir

    // Ninguno de 0.1/0.2/0.3 tiene representación binaria exacta (igual
    // que 1/3 no tiene decimales exactos en base 10) — == compara bits,
    // no el valor matemático que "parece" tener el código fuente.
    std::cout << "float:  a=" << a_f << "  b=" << b_f
               << "  (a == b)=" << (a_f == b_f) << "\n";
    std::cout << "double: a=" << a_d << "  b=" << b_d
               << "  (a == b)=" << (a_d == b_d) << "\n";

    double epsilon = 1e-9; // margen de tolerancia
    // La diferencia real entre a_d y b_d es del orden de 1e-17 — mucho
    // menor que epsilon, así que esta comparación sí los da por iguales
    // aunque == no (ver bloque de arriba).
    bool iguales_con_margen = std::abs(a_d - b_d) < epsilon;
    std::cout << "double con epsilon: iguales=" << iguales_con_margen << "\n";
}
