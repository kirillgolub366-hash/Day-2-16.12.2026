#include "../include/storage.hpp"
#include "../include/exceptions.hpp"
#include <fstream>
#include <sstream>
#include <filesystem>

namespace taskflow {

    std::string CsvStorage::escape_field(const std::string& text) {
        std::string out;
        out.reserve(text.size());
        for (char c : text) {
            if (c == '\\') out += "\\\\";
            else if (c == ';') out += "\\;";
            else if (c == '\n') out += "\\n";
            else out += c;
        }
        return out;
    }

    std::string CsvStorage::unescape_field(const std::string& text) {
        std::string out;
        out.reserve(text.size());
        for (size_t i = 0; i < text.size(); ++i) {
            if (text[i] == '\\' && i + 1 < text.size()) {
                char next = text[++i];
                if (next == ';') out += ';';
                else if (next == 'n') out += '\n';
                else out += next;
            } else {
                out += text[i];
            }
        }
        return out;
    }

    bool CsvStorage::save_all(const std::vector<Task>& tasks) {
        std::filesystem::path p(filepath_);
        if (p.has_parent_path()) {
            std::filesystem::create_directories(p.parent_path());
        }
        std::ofstream out(filepath_);
        if (!out.is_open()) {
            throw StorageError("Не удалось открыть файл для записи: " + filepath_);
        }
        for (const auto& t : tasks) {
            out << t.id << ";"
                << escape_field(t.title) << ";"
                << static_cast<int>(t.priority) << ";"
                << (t.is_done ? 1 : 0) << "\n";
        }
        return true;
    }

    std::vector<Task> CsvStorage::load_all() {
        if (!std::filesystem::exists(filepath_)) {
            return {};
        }
        std::ifstream in(filepath_);
        if (!in.is_open()) {
            throw StorageError("Не удалось открыть файл для чтения: " + filepath_);
        }

        std::vector<Task> result;
        std::string line;
        while (std::getline(in, line)) {
            if (line.empty()) continue;

            std::vector<std::string> parts;
            std::string current;
            bool escaped = false;
            for (char c : line) {
                if (escaped) {
                    current += '\\';
                    current += c;
                    escaped = false;
                } else if (c == '\\') {
                    escaped = true;
                } else if (c == ';') {
                    parts.push_back(current);
                    current.clear();
                } else {
                    current += c;
                }
            }
            parts.push_back(current);

            if (parts.size() != 4) {
                throw StorageError("Повреждена строка CSV-файла: " + line);
            }

            try {
                int id = std::stoi(parts[0]);
                std::string title = unescape_field(parts[1]);
                int prio = std::stoi(parts[2]);
                bool done = (std::stoi(parts[3]) == 1);
                TaskStatus st = done ? TaskStatus::DONE : TaskStatus::NEW;
                result.push_back(Task{id, title, static_cast<Priority>(prio), st, done});
            } catch (const std::exception&) {
                throw StorageError("Ошибка разбора данных в CSV-файле: " + line);
            }
        }
        return result;
    }

    std::optional<Task> CsvStorage::find_by_id(int task_id) const {
        CsvStorage self(filepath_);
        for (const auto& t : self.load_all()) {
            if (t.id == task_id) return t;
        }
        return std::nullopt;
    }

}
