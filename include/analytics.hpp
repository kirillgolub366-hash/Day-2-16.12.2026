#pragma once
#include <map>
#include <string>
#include <vector>
#include "models.hpp"

namespace taskflow {

    struct SummaryReport {
        size_t total = 0;
        size_t done = 0;
        double completion_rate = 0.0;
        std::map<int, size_t> by_priority;
    };

    SummaryReport build_summary(const std::vector<Task>& tasks);
    std::string render_markdown_report(const std::vector<Task>& tasks);

}
