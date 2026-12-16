#pragma once
#include <string>
#include <vector>
#include <optional>
#include "contracts.hpp"

namespace taskflow {

    class CsvStorage : public IStorage {
    private:
        std::string filepath_;
        static std::string escape_field(const std::string& text);
        static std::string unescape_field(const std::string& text);

    public:
        explicit CsvStorage(std::string filepath = "data/tasks.csv")
            : filepath_(std::move(filepath)) {}

        bool save_all(const std::vector<Task>& tasks) override;
        std::vector<Task> load_all() override;
        std::optional<Task> find_by_id(int task_id) const override;
    };

}
