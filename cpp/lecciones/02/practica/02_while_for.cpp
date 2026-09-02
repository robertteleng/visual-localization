// Ejercicio: contar de 0 a 4 imprimiendo cada valor, primero con while,
// luego con for — misma salida, dos sintaxis distintas.
#include<iostream>

int main() {
    int num = 0;

    while(num < 5) {
        std::cout <<num <<"\n";

        num++;
    }

    for(int i=0; i< 5; i++) {
        std::cout <<i <<"\n";
    }
}