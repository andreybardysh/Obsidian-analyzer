from pathlib import Path
import sys

def folder_check(content: Path) -> tuple[list[Path], list[Path]]:
    folders = []
    files = []

    for el in content.iterdir():
        if el.is_file():
            files.append(el)
        elif el.is_dir():
            folders.append(el)
            temp_folders, temp_files = folder_check(el)
            folders.extend(temp_folders)
            files.extend(temp_files)

    return (folders, files)


temp_path = input("Enter directory path: ").strip('"')
path = Path(temp_path)

if not path.exists():
    sys.exit("Path not found.")
elif not path.is_dir():
    sys.exit("The specified path is not a directory.")



folders, files = folder_check(path)

print(f"Folders count -> {len(folders)}")
print(f"Files count -> {len(files)}")


