#pragma once
#include <string>

namespace taskflow::config {
    constexpr const char* APP_NAME = "TaskFlow";
    constexpr const char* APP_VERSION = "0.1.0";
    constexpr const char* DEFAULT_STORAGE_PATH = "tasks.json";
    constexpr int MAX_TITLE_LENGTH = 100;

    std::string get_banner();
}
