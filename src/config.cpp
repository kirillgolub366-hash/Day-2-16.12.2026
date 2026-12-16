#include "config.hpp"

namespace taskflow::config {
    std::string get_banner() {
        return std::string("=== ") + APP_NAME + " v" + APP_VERSION + " (C++) ===";
    }
}
