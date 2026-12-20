from pathlib import Path
import shutil


def organize_jpg_files(source_dir, destination_dir):
    """
    Move JPG files from source directory to destination directory.
    Duplicate filenames are handled automatically.
    """
    source = Path(source_dir).expanduser().resolve()
    destination = Path(destination_dir).expanduser().resolve()

    if not source.exists():
        raise FileNotFoundError(f"Source folder does not exist: {source}")

    if not source.is_dir():
        raise NotADirectoryError(f"Source path is not a directory: {source}")

    if source == destination:
        raise ValueError("Source and destination folders cannot be the same.")

    destination.mkdir(parents=True, exist_ok=True)

    moved_files = []
    skipped_files = []

    for file_path in source.iterdir():
        if not file_path.is_file() or file_path.suffix.lower() != ".jpg":
            continue

        target_path = destination / file_path.name

        counter = 1
        while target_path.exists():
            target_path = destination / f"{file_path.stem}_{counter}{file_path.suffix}"
            counter += 1

        try:
            shutil.move(str(file_path), str(target_path))
            moved_files.append(target_path.name)
        except OSError as error:
            skipped_files.append((file_path.name, str(error)))

    return moved_files, skipped_files
