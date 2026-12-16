#pragma once
#include <string>

namespace taskflow {

    class Logger {
    private:
        std::string path_;

    public:
        explicit Logger(std::string path = "logs/taskflow.log");
        void log(const std::string& level, const std::string& module, const std::string& message);
        void info(const std::string& module, const std::string& message);
        void warning(const std::string& module, const std::string& message);
        void error(const std::string& module, const std::string& message);
    };

}
