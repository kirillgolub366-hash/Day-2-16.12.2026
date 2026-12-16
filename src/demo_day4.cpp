#include <iostream>
#include "../include/manager.hpp"
#include "../include/exceptions.hpp"

int main() {
    using namespace taskflow;
    TaskManager mgr;

    Task t1 = mgr.add_task("Setup logging", Priority::HIGH);
    std::cout << "Created task #" << t1.id << "\n";

    try {
        mgr.add_task("   ", Priority::MEDIUM);
    } catch (const ValidationError& err) {
        std::cout << "[Caught ValidationError] " << err.what() << "\n";
    }

    try {
        mgr.add_task("Valid title", static_cast<Priority>(-5));
    } catch (const ValidationError& err) {
        std::cout << "[Caught ValidationError] " << err.what() << "\n";
    }

    try {
        mgr.delete_task(999);
    } catch (const TaskNotFoundError& err) {
        std::cout << "[Caught TaskNotFoundError] " << err.what() << "\n";
    }

    mgr.delete_task(t1.id);
    std::cout << "Finished safely.\n";
    return 0;
}
