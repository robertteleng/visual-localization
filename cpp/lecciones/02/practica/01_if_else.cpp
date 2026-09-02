// Ejercicio: dado un número fijo, decir si es positivo, negativo o cero
// usando if / else if / else.
#include <iostream>

int main() {
    int numero = -5;

    if (numero < 0) {
        std::cout <<"Numero negativo\n";
    }  else if(numero > 0) {
        std::cout <<"Numero positivo\n";
    } else {
        std::cout <<"numero es 0\n";
     }   
}