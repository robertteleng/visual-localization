// Ejercicio: leer un número por teclado (std::cin) y decir si está
// dentro del rango 0-99 (inclusive), usando &&. Si la lectura falla
// (el usuario no escribió un número), avisar por stderr y abortar.
#include<iostream>

int main() {

    int num;
    std::cout << "Introduce un número: ";
    std::cin >> num;

    // Si cin falla, num NO se toca — se queda con el valor de antes (aquí,
    // sin inicializar: contenido indefinido, no fiable). Por eso hay que
    // salir aquí, antes de llegar a usar num para nada.
    if (std::cin.fail()){
        std::cerr <<"No es un numero\n";
        return 1;
    }

    if(num >= 0 && num <= 99 ) {
        std::cout <<"dentro del rango\n";
    } else {
        std::cout <<"fuera del rango\n";
    }
}