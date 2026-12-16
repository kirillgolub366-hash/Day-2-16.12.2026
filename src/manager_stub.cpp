#include <iostream>
#include "../include/models.hpp"
#include "../include/contracts.hpp"

namespace taskflow {

    class StubTaskManager : public ITaskManager {
    public:
        Task add_task(const std::string& title, Priority priority = Priority::MEDIUM) override {
            return Task{1, title, priority, TaskStatus::NEW, false};
        }

        std::vector<Task> get_all() const override {
            return {Task{1, "Test stub task", Priority::HIGH, TaskStatus::NEW, false}};
        }

        bool complete_task(int /*task_id*/) override { return true; }
        bool delete_task(int /*task_id*/) override { return true; }
    };

}

int main() {
    taskflow::StubTaskManager mgr;
    auto t = mgr.add_task("Check contracts", taskflow::Priority::HIGH);
    std::cout << "Stub OK: #" << t.id << " " << t.title << std::endl;
    return 0;
}
