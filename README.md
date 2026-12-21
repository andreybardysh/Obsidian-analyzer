
# Obsidian Analyzer

## English

### Overview

Obsidian Analyzer is a Python command-line tool designed to analyze Obsidian vaults and directories.

The project is currently in early development.

### Features

- Recursive directory scanning.
- Counting files and folders.
- Scanning nested directories.
- User-defined directory path.
- Directory path validation.

### Technologies

- Python
- pathlib — file system operations.
- sys — program termination and error reporting.

### Requirements

- Python 3.9 or newer.
- No external dependencies.

### Usage

1. Download or clone the repository.
2. Open a terminal in the project directory.
3. Run the program:

   ```bash
   python main.py
   ```

4. Enter the path to the directory you want to analyze.

### Example output

```text
Folders count -> 15
Files count -> 120
```

### Roadmap

- [x] Recursive directory scanning.
- [x] Counting files and folders.
- [x] Directory path validation.
- [ ] Markdown file filtering.
- [ ] Displaying file information.
- [ ] File metadata analysis.
- [ ] File sorting and filtering.
- [ ] Note content analysis.
- [ ] Statistics visualization.

---

## Русский

### Описание

Obsidian Analyzer — консольная программа на Python, предназначенная для анализа хранилищ Obsidian и директорий.

В настоящий момент проект находится на ранней стадии разработки.

### Функциональность

- Рекурсивное сканирование директорий.
- Подсчёт файлов и папок.
- Сканирование вложенных директорий.
- Ввод пути пользователем.
- Проверка корректности пути.

### Технологии

- Python
- pathlib — работа с файловой системой.
- sys — завершение программы и вывод сообщений об ошибках.

### Требования

- Python версии 3.9 или новее.
- Дополнительные зависимости не требуются.

### Запуск

1. Скачайте или клонируйте репозиторий.
2. Откройте терминал в директории проекта.
3. Запустите программу:

   ```bash
   python main.py
   ```

4. Введите путь к директории, которую необходимо проанализировать.

### Пример результата

```text
Folders count -> 15
Files count -> 120
```

### План разработки

- [x] Рекурсивное сканирование директорий.
- [x] Подсчёт файлов и папок.
- [x] Проверка корректности пути.
- [ ] Фильтрация Markdown-файлов.
- [ ] Отображение информации о файлах.
- [ ] Анализ метаданных файлов.
- [ ] Сортировка и фильтрация файлов.
- [ ] Анализ содержимого заметок.
- [ ] Визуализация статистики.
