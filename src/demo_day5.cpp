#include <iostream>
#include <filesystem>
#include "../include/storage.hpp"
#include "../include/manager.hpp"

int main() {
    using namespace taskflow;
    std::filesystem::remove("data/tasks.csv");

    {
        TaskManager mgr1(std::make_unique<CsvStorage>("data/tasks.csv"));
        mgr1.add_task("Task 1; with semicolon", Priority::HIGH);
        mgr1.add_task("Task 2", Priority::MEDIUM);
        auto t3 = mgr1.add_task("Task 3", Priority::CRITICAL);
        mgr1.complete_task(t3.id);
    }

    TaskManager mgr2(std::make_unique<CsvStorage>("data/tasks.csv"));
    auto restored = mgr2.get_all_tasks();
    std::cout << "Restored tasks: " << restored.size() << "\n";
    auto t4 = mgr2.add_task("Task 4 after restart", Priority::LOW);
    std::cout << "Next ID: #" << t4.id << "\n";
    return 0;
}
