#include "../include/cli.hpp"
#include "../include/exceptions.hpp"
#include <iostream>

namespace taskflow {

    CLIController::CLIController(TaskManager& mgr) : mgr_(mgr) {
        register_commands();
    }

    void CLIController::print_table(const std::vector<Task>& tasks) {
        if (tasks.empty()) {
            std::cout << "Список задач пуст.\n";
            return;
        }
        for (const auto& t : tasks) {
            std::cout << "[" << (t.is_done ? "x" : " ") << "] #" << t.id
                      << " (P" << static_cast<int>(t.priority) << ") " << t.title << "\n";
        }
    }

    void CLIController::register_commands() {
        commands_["exit"] = [](std::stringstream&) { return false; };
        commands_["list"] = [this](std::stringstream&) {
            print_table(mgr_.get_all_tasks());
            return true;
        };
        commands_["add"] = [this](std::stringstream& ss) {
            int prio = 2;
            if (!(ss >> prio)) throw ValidationError("Укажите приоритет от 1 до 4");
            std::string title;
            std::getline(ss, title);
            Task t = mgr_.add_task(title, static_cast<Priority>(prio));
            std::cout << "[OK] Добавлена #" << t.id << "\n";
            return true;
        };
        commands_["done"] = [this](std::stringstream& ss) {
            int id = 0;
            if (!(ss >> id)) throw ValidationError("Укажите числовой ID");
            mgr_.complete_task(id);
            std::cout << "[OK] Выполнена #" << id << "\n";
            return true;
        };
        commands_["del"] = [this](std::stringstream& ss) {
            int id = 0;
            if (!(ss >> id)) throw ValidationError("Укажите числовой ID");
            mgr_.delete_task(id);
            std::cout << "[OK] Удалена #" << id << "\n";
            return true;
        };
        commands_["stats"] = [this](std::stringstream&) {
            auto all = mgr_.get_all_tasks();
            int done = 0;
            for (const auto& t : all) if (t.is_done) ++done;
            std::cout << "Всего: " << all.size() << ", выполнено: " << done
                      << ", осталось: " << (all.size() - done) << "\n";
            return true;
        };
        commands_["filter"] = [this](std::stringstream& ss) {
            int prio = 2;
            if (!(ss >> prio)) throw ValidationError("Укажите приоритет от 1 до 4");
            print_table(mgr_.get_by_priority(static_cast<Priority>(prio)));
            return true;
        };
    }

    void CLIController::run() {
        std::cout << "=== TaskFlow C++ CLI (Command Dispatch Table) ===\n";
        std::cout << "Команды: add <prio> <title> | list | done <id> | del <id> | stats | filter <prio> | exit\n";

        std::string line;
        while (std::cout << "\ntaskflow> " && std::getline(std::cin, line)) {
            std::stringstream ss(line);
            std::string cmd;
            ss >> cmd;
            if (cmd.empty()) continue;

            try {
                auto it = commands_.find(cmd);
                if (it == commands_.end()) {
                    std::cout << "Неизвестная команда.\n";
                } else if (!it->second(ss)) {
                    break;
                }
            } catch (const TaskFlowError& err) {
                std::cout << "[Ошибка] " << err.what() << "\n";
            }
        }
    }

}
