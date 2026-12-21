from pathlib import Path
import sys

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



temp_path = input("Enter directory path: ").strip('"')
path = Path(temp_path)

if not path.exists():
    sys.exit("Path not found.")
elif not path.is_dir():
    sys.exit("The specified path is not a directory.")


folders, files = scan_directory(path)
md_files, json_files, other_files = categorize_files(files)


print("=== Obsidian Analyzer ===")
print()
print(f"Folders: {len(folders)}")
print(f"Total files: {len(files)}")
print()
print("File categories:")
print(f"  Markdown: {len(md_files)}")
print(f"  JSON: {len(json_files)}")
print(f"  Other: {len(other_files)}")


