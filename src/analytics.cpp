#include "../include/analytics.hpp"
#include <cmath>
#include <sstream>

namespace taskflow {

    SummaryReport build_summary(const std::vector<Task>& tasks) {
        SummaryReport rep;
        rep.total = tasks.size();
        for (const auto& t : tasks) {
            if (t.is_done) {
                ++rep.done;
            }
            rep.by_priority[static_cast<int>(t.priority)]++;
        }
        if (rep.total > 0) {
            double raw = (static_cast<double>(rep.done) / static_cast<double>(rep.total)) * 100.0;
            rep.completion_rate = std::round(raw * 10.0) / 10.0;
        }
        return rep;
    }

    std::string render_markdown_report(const std::vector<Task>& tasks) {
        SummaryReport rep = build_summary(tasks);
        std::ostringstream out;
        out << "# Аналитический отчёт TaskFlow C++ v1.0.0\n\n"
            << "- **Всего задач:** " << rep.total << "\n"
            << "- **Выполнено:** " << rep.done << " (" << rep.completion_rate << "%)\n\n"
            << "## Распределение по приоритетам\n";
        for (const auto& [prio, count] : rep.by_priority) {
            out << "- **P" << prio << ":** " << count << "\n";
        }
        return out.str();
    }

}
