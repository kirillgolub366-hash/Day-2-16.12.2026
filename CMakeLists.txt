cmake_minimum_required(VERSION 3.16)
project(TaskFlow LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

if(MSVC)
    add_compile_options(/W4 /WX)
else()
    add_compile_options(-Wall -Wextra -Wpedantic -Werror)
endif()

include_directories(include)

add_library(taskflow_core STATIC
    src/validator.cpp
    src/storage.cpp
    src/events.cpp
    src/logger.cpp
    src/manager.cpp
    src/cli.cpp
)

add_executable(taskflow_cli src/main.cpp)
target_link_libraries(taskflow_cli PRIVATE taskflow_core)

enable_testing()
add_executable(test_runner tests/test_runner.cpp)
target_link_libraries(test_runner PRIVATE taskflow_core)
add_test(NAME UnitAndIntegrationTests COMMAND test_runner)
