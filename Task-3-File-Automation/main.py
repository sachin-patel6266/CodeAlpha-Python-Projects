from pathlib import Path
from file_organizer import organize_jpg_files


def main():
    print("=" * 50)
    print("         JPG FILE AUTOMATION TOOL")
    print("=" * 50)

    source_input = input("\nEnter source folder path: ").strip().strip('"')

    if not source_input:
        print("Error: Source folder cannot be empty.")
        return

    destination_input = input(
        "Enter destination folder path (press Enter for organized_images): "
    ).strip().strip('"')

    source = Path(source_input).expanduser()

    destination = (
        Path(destination_input).expanduser()
        if destination_input
        else Path("organized_images")
    )

    try:
        moved_files, skipped_files = organize_jpg_files(
            source, destination
        )

        print("\n" + "=" * 50)
        print("         ORGANIZATION REPORT")
        print("=" * 50)

        print(f"Files moved successfully: {len(moved_files)}")

        for filename in moved_files:
            print(f"MOVED: {filename}")

        print(f"Files skipped: {len(skipped_files)}")

        for filename, error in skipped_files:
            print(f"SKIPPED: {filename} - {error}")

        print(f"\nDestination: {destination.resolve()}")
        print("File organization completed.")

    except (FileNotFoundError, NotADirectoryError, ValueError, OSError) as error:
        print(f"\nError: {error}")


if __name__ == "__main__":
    main()