#include "../include/logger.hpp"
#include <fstream>
#include <filesystem>
#include <chrono>
#include <ctime>
#include <iomanip>
#include <sstream>

namespace taskflow {

    Logger::Logger(std::string path) : path_(std::move(path)) {
        std::filesystem::path p(path_);
        if (p.has_parent_path()) {
            std::filesystem::create_directories(p.parent_path());
        }
    }

    void Logger::log(const std::string& level, const std::string& module, const std::string& message) {
        auto now = std::chrono::system_clock::now();
        std::time_t now_c = std::chrono::system_clock::to_time_t(now);
        std::tm tm_buf{};
#ifdef _WIN32
        localtime_s(&tm_buf, &now_c);
#else
        localtime_r(&now_c, &tm_buf);
#endif
        std::ostringstream ts;
        ts << std::put_time(&tm_buf, "%Y-%m-%d %H:%M:%S");

        std::ofstream out(path_, std::ios::app);
        if (out.is_open()) {
            out << "[" << ts.str() << "] [" << level << "] [" << module << "] " << message << "\n";
        }
    }

    void Logger::info(const std::string& module, const std::string& message) {
        log("INFO", module, message);
    }

    void Logger::warning(const std::string& module, const std::string& message) {
        log("WARNING", module, message);
    }

    void Logger::error(const std::string& module, const std::string& message) {
        log("ERROR", module, message);
    }

}
