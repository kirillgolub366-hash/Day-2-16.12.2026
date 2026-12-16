#pragma once
#include <string>

namespace taskflow {

    enum class Priority {
        LOW = 1,
        MEDIUM = 2,
        HIGH = 3,
        CRITICAL = 4
    };

    enum class TaskStatus {
        NEW,
        IN_PROGRESS,
        DONE
    };

    struct Task {
        int id = 0;
        std::string title;
        Priority priority = Priority::MEDIUM;
        TaskStatus status = TaskStatus::NEW;
        bool is_done = false;
    };

}
