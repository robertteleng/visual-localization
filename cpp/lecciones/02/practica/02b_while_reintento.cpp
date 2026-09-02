// Ejercicio: leer un número por teclado, y si la lectura falla, volver
// a pedirlo (en vez de abortar) hasta conseguir uno válido. Usa
// do-while porque hay que leer al menos una vez antes de poder saber
// si falló.
#include<iostream>

int main() {

    // int num;
    // bool fail_num = false;

    // do {

    //     std::cout<<"Escribe un numero\n";
    //     std::cin >> num;

    //     fail_num = std::cin.fail();

    //     if (fail_num) {
    //         std::cin.clear();
    //         std::cin.ignore(1000, '\n');
    //     }
    // } while(fail_num);

    // std::cout << "Número válido leído: " << num << "\n";


    int num;
    bool fail_num = true; // arranca en true para forzar la primera vuelta, ya que aún no hemos leído nada

    while(fail_num) {

        std::cout<<"Escribe un numero\n";
        std::cin >> num;

        // Guardar el resultado ANTES de limpiar: si comprobáramos
        // cin.fail() después de clear(), siempre daría false (clear()
        // borra el estado de fallo) y el bucle cortaría aunque esta
        // vuelta hubiera fallado.
        fail_num = std::cin.fail();

        if (fail_num) {
            std::cin.clear();
            std::cin.ignore(1000, '\n');
        }
    }
    // Fuera de las llaves del while a propósito: si estuviera dentro, se
    // imprimiría en cada vuelta (incluidas las fallidas, con num a medio
    // leer) en vez de una sola vez al conseguir un número válido.
    std::cout << "Número válido leído: " << num << "\n";
}

