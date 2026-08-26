#include <iostream>

// int main () {
//     int v[3];
//     v[7] = 1;
//     std::cout <<"dia 1\n";
// }


int main () {
    std::cout << "int occupied" << sizeof(int) << "\n";
    std::cout << "float occupied" <<sizeof(float) << "\n";
    std::cout << "double occupied" <<sizeof(double) << "\n";
    std::cout << "long occupied" <<sizeof(long) << "\n";
    std::cout << "bool occupied" <<sizeof(bool) << "\n";
    std::cout << "char occupied" <<sizeof(char) << "\n";

    int *p;
    std::cout << sizeof(p) << "\n";

}