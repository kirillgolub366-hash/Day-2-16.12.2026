#pragma once
#include <functional>
#include <sstream>
#include <string>
#include <unordered_map>
#include "manager.hpp"

namespace taskflow {

    class CLIController {
    private:
        TaskManager& mgr_;
        using CommandHandler = std::function<bool(std::stringstream&)>;
        std::unordered_map<std::string, CommandHandler> commands_;

        static void print_table(const std::vector<Task>& tasks);
        void register_commands();

    public:
        explicit CLIController(TaskManager& mgr);
        void run();
    };

}
