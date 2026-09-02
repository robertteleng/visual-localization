// Ejercicio: como 01b_if_rango, pero además, si el número está dentro
// de rango, decir si es par o impar con un if anidado dentro del if
// de rango.
#include<iostream>

int main() {
    int num;
    std::cout << "Introduce un número: ";
    std::cin >> num;

    if (std::cin.fail()){
        std::cerr <<"No es un numero\n";
        return 1;
    }

    // El if de par/impar está anidado DENTRO de este bloque, así que si
    // num queda fuera de rango nunca se evalúa — se salta directo al
    // else de "fuera del rango" de más abajo.
    if(num >= 0 && num <= 99 ) {
        std::cout <<"dentro del rango\n";

        if(num % 2 == 0) { // % 2 == 0: sin resto al dividir entre 2 → par
            std::cout <<"numero par \n";

        } else {
            std::cout <<"nuemro impar\n";

        }
    } else {
        std::cout <<"fuera del rango\n";
    }

}

