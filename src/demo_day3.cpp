#include <iostream>
#include <stdexcept>
#include "../include/manager.hpp"

int main() {
    using namespace taskflow;
    TaskManager mgr;

    Task t1 = mgr.add_task("Isolate domain logic", Priority::HIGH, {"day3", "cpp"});
    Task t2 = mgr.add_task("Implement validator", Priority::CRITICAL);
    std::cout << "Total tasks: " << mgr.get_all_tasks().size() << "\n";

    try {
        mgr.add_task("A", static_cast<Priority>(10));
    } catch (const std::invalid_argument& err) {
        std::cout << "Validator rejected invalid data: " << err.what() << "\n";
    }

    mgr.complete_task(t1.id);
    std::cout << "High priority count: " << mgr.get_by_priority(Priority::HIGH).size() << "\n";

    mgr.delete_task(t2.id);
    std::cout << "Remaining tasks: " << mgr.get_all_tasks().size() << "\n";
    return 0;
}
