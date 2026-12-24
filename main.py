from pathlib import Path
import sys
import subprocess

def scan_directory(content: Path) -> tuple[list[Path], list[Path]]:
    folders = []
    files = []

    for el in content.iterdir():
        if el.is_file():
            files.append(el)
        elif el.is_dir():
            folders.append(el)
            temp_folders, temp_files = scan_directory(el)
            folders.extend(temp_folders)
            files.extend(temp_files)

    return (folders, files)


def categorize_files(files: list[Path]) -> tuple[list[Path], list[Path], list[Path]]:
    md_files = []
    json_files = []
    other_files = []

    for el in files:
        if el.suffix == ".json": 
            json_files.append(el)
        elif el.suffix == ".md": 
            md_files.append(el)
        else:
            other_files.append(el)

    return md_files, json_files, other_files


def display_files(files: list[Path]) -> None:
    for el in files:
        print(el.name)


def path_entry() -> Path:
    temp_path = input("Enter directory path: ").strip('"')
    path = Path(temp_path)

    if not path.exists():
        sys.exit("Path not found.")
    elif not path.is_dir():
        sys.exit("The specified path is not a directory.")

    return path


def write_headline() -> None: 
    subprocess.run("cls", shell=True) 
    print("=== Obsidian Analyzer ===")
    print()


def show_menu(folders: list[Path], files: list[Path], md_files: list[Path], json_files: list[Path], other_files: list[Path]) -> None:
    write_headline()
    
    print(f"Folders: {len(folders)}")
    print(f"Total files: {len(files)}")
    print()
    print("File categories:")
    print(f"  Markdown: {len(md_files)}")
    print(f"  JSON: {len(json_files)}")
    print(f"  Other: {len(other_files)}")
    print()
    print("-" * 50)
    print()
    print("    1. Display all files")
    print("    2. Display all folders")
    print("    3. Display Markdown files")
    print("    4. Display JSON files")
    print("    5. Display other files")
    print("    6. Another path")
    print("    0. Exit")
    print()


def main() -> None:
    write_headline()

    path = path_entry()

    folders, files = scan_directory(path)
    md_files, json_files, other_files = categorize_files(files)

    while True:
        show_menu(folders, files, md_files, json_files, other_files)

        operation = input("Select an option: ")

        if operation == "1":
            write_headline()
            display_files(files)
            print()
            input("Press Enter to return to the menu: ")

        elif operation == "2":
            write_headline()
            print(folders)
            print()
            input("Press Enter to return to the menu: ")


        elif operation == "3":
            write_headline()
            print(md_files)
            print()
            input("Press Enter to return to the menu: ")

        elif operation == "4":
            write_headline()
            print(json_files)
            print()
            input("Press Enter to return to the menu: ")

        elif operation == "5":
            write_headline()
            print(other_files)
            print()
            input("Press Enter to return to the menu: ")

        elif operation == "6":
            write_headline()
            path = path_entry()
            folders, files = scan_directory(path)
            md_files, json_files, other_files = categorize_files(files)


        elif operation == "0":
            write_headline()
            break

        else:
            print("Wrong operation, try again")
            input("Press Enter to return to the menu: ")

    print("End of program")

main()