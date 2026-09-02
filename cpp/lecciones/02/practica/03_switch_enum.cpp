// Ejercicio: declarar un enum class con 3 colores y usar un switch para
// imprimir el nombre del color activo, con su break correspondiente.
#include<iostream>

int main() {

    enum class RGB {RED, GREEN, BLUE}; // "class" evita usar RED/GREEN/BLUE a secas, sin RGB::, a diferencia del enum viejo de C

    RGB color = RGB :: GREEN;

    // switch necesita una variable con un valor (color), no el nombre
    // del tipo (RGB) — y cada case debe ir cualificado con RGB:: por lo
    // mismo que el enum class de arriba.
    // switch (color) {
    //     case RGB :: RED:
    //         std::cout <<"color rojo\n";
    //         break; // sin esto, cae al siguiente case (fall-through)
    //     case RGB :: GREEN:
    //         std::cout <<"color verde\n";
    //         break;
    //     case RGB :: BLUE:
    //         std::cout <<"color azul\n";
    //         break;
    // }

    switch (color) {
        case RGB :: RED:
            std::cout <<"color rojo\n";
            break; // sin esto, cae al siguiente case (fall-through)
        case RGB :: GREEN:
            std::cout <<"color verde\n";
            break;
        case RGB :: BLUE:
            std::cout <<"color azul\n";
            break;
    }

}
