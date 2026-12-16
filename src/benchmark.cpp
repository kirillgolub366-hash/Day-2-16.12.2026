#include <iostream>
#include <chrono>
#include <filesystem>
#include "../include/storage.hpp"
#include "../include/events.hpp"
#include "../include/manager.hpp"

int main() {
    using namespace taskflow;
    auto tmp = std::filesystem::temp_directory_path() / "taskflow_bench.csv";
    std::filesystem::remove(tmp);

    EventBus bus;
    TaskManager mgr(std::make_unique<CsvStorage>(tmp.string()), bus, false);

    auto start = std::chrono::high_resolution_clock::now();
    for (int i = 1; i <= 20000; ++i) {
        mgr.add_task("Task #" + std::to_string(i), static_cast<Priority>((i % 4) + 1));
    }
    for (int i = 1; i <= 20000; i += 2) {
        mgr.complete_task(i);
    }
    mgr.flush();
    auto end = std::chrono::high_resolution_clock::now();

    double ms = std::chrono::duration<double, std::milli>(end - start).count();
    std::cout << "C++ O(1) unordered_map + batch flush (20 000 add + 10 000 complete): "
              << ms << " мс\n";

    std::filesystem::remove(tmp);
    return 0;
}
