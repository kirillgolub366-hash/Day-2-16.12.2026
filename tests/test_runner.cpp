#include <cassert>
#include <iostream>
#include <filesystem>
#include <fstream>
#include <memory>
#include "../include/models.hpp"
#include "../include/contracts.hpp"
#include "../include/validator.hpp"
#include "../include/events.hpp"
#include "../include/manager.hpp"
#include "../include/storage.hpp"
#include "../include/exceptions.hpp"

using namespace taskflow;

class MockStorage : public IStorage {
public:
    std::vector<Task> mem;
    bool simulate_io_error = false;

    bool save_all(const std::vector<Task>& tasks) override {
        if (simulate_io_error) {
            throw StorageError("Simulated disk error");
        }
        mem = tasks;
        return true;
    }

    std::vector<Task> load_all() override {
        return mem;
    }

    std::optional<Task> find_by_id(int task_id) const override {
        for (const auto& t : mem) {
            if (t.id == task_id) return t;
        }
        return std::nullopt;
    }
};

void test_1_add_task_success() {
    EventBus bus;
    TaskManager mgr(std::make_unique<MockStorage>(), bus);
    Task t = mgr.add_task("Unit test C++", Priority::HIGH);
    assert(t.id == 1 && t.title == "Unit test C++" && !t.is_done);
}

void test_2_invalid_title_throws() {
    EventBus bus;
    TaskManager mgr(std::make_unique<MockStorage>(), bus);
    bool thrown = false;
    try { mgr.add_task("  ", Priority::MEDIUM); }
    catch (const ValidationError&) { thrown = true; }
    assert(thrown);
}

void test_3_invalid_priority_throws() {
    bool thrown = false;
    try { validate_task_data("Valid title", 99); }
    catch (const ValidationError&) { thrown = true; }
    assert(thrown);
}

void test_4_complete_task_updates_status() {
    EventBus bus;
    TaskManager mgr(std::make_unique<MockStorage>(), bus);
    Task t = mgr.add_task("Complete me", Priority::LOW);
    Task done = mgr.complete_task(t.id);
    assert(done.is_done && done.status == TaskStatus::DONE);
}

void test_5_complete_nonexistent_throws() {
    EventBus bus;
    TaskManager mgr(std::make_unique<MockStorage>(), bus);
    bool thrown = false;
    try { mgr.complete_task(999); }
    catch (const TaskNotFoundError&) { thrown = true; }
    assert(thrown);
}

void test_6_delete_task_works() {
    EventBus bus;
    TaskManager mgr(std::make_unique<MockStorage>(), bus);
    Task t = mgr.add_task("Delete me", Priority::MEDIUM);
    mgr.delete_task(t.id);
    assert(mgr.get_all_tasks().empty());
}

void test_7_delete_nonexistent_throws() {
    EventBus bus;
    TaskManager mgr(std::make_unique<MockStorage>(), bus);
    bool thrown = false;
    try { mgr.delete_task(-5); }
    catch (const TaskNotFoundError&) { thrown = true; }
    assert(thrown);
}

void test_8_storage_io_error_propagates() {
    EventBus bus;
    auto mock = std::make_unique<MockStorage>();
    MockStorage* raw_ptr = mock.get();
    TaskManager mgr(std::move(mock), bus);
    raw_ptr->simulate_io_error = true;

    bool thrown = false;
    try { mgr.add_task("Will fail", Priority::HIGH); }
    catch (const StorageError&) { thrown = true; }
    assert(thrown);
}

void test_9_csv_integration_temp_dir() {
    auto tmp_file = std::filesystem::temp_directory_path() / "taskflow_day7_test.csv";
    std::filesystem::remove(tmp_file);

    {
        EventBus bus;
        TaskManager mgr1(std::make_unique<CsvStorage>(tmp_file.string()), bus);
        mgr1.add_task("Persisted; task", Priority::CRITICAL);
    }

    EventBus bus2;
    TaskManager mgr2(std::make_unique<CsvStorage>(tmp_file.string()), bus2);
    auto all = mgr2.get_all_tasks();
    assert(all.size() == 1 && all[0].title == "Persisted; task");
    std::filesystem::remove(tmp_file);
}

int main() {
    test_1_add_task_success();
    test_2_invalid_title_throws();
    test_3_invalid_priority_throws();
    test_4_complete_task_updates_status();
    test_5_complete_nonexistent_throws();
    test_6_delete_task_works();
    test_7_delete_nonexistent_throws();
    test_8_storage_io_error_propagates();
    test_9_csv_integration_temp_dir();

    std::cout << "[PASS] All 9 C++ unit & integration tests passed!\n";
    return 0;
}
