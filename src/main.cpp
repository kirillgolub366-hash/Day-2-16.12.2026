#include <iostream>
#include "config.hpp"

int main() {
    std::cout << taskflow::config::get_banner() << std::endl;
    return 0;
}
