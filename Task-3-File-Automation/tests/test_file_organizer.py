import unittest
import tempfile

from pathlib import Path
from file_organizer import organize_jpg_files


class TestFileOrganizer(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.base = Path(self.temp_dir.name)

        self.source = self.base / "source"
        self.destination = self.base / "destination"

        self.source.mkdir()

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_move_jpg_files(self):
        (self.source / "photo.jpg").write_text("image data")

        moved, skipped = organize_jpg_files(
            self.source, self.destination
        )

        self.assertEqual(len(moved), 1)
        self.assertEqual(len(skipped), 0)
        self.assertTrue(
            (self.destination / "photo.jpg").exists()
        )

    def test_ignore_non_jpg_files(self):
        (self.source / "document.txt").write_text("text data")

        moved, skipped = organize_jpg_files(
            self.source, self.destination
        )

        self.assertEqual(len(moved), 0)
        self.assertTrue(
            (self.source / "document.txt").exists()
        )

    def test_duplicate_filename(self):
        (self.source / "photo.jpg").write_text("new image")

        self.destination.mkdir()
        (self.destination / "photo.jpg").write_text("old image")

        moved, skipped = organize_jpg_files(
            self.source, self.destination
        )

        self.assertIn("photo_1.jpg", moved)
        self.assertTrue(
            (self.destination / "photo.jpg").exists()
        )
        self.assertTrue(
            (self.destination / "photo_1.jpg").exists()
        )

    def test_invalid_source_folder(self):
        invalid_source = self.base / "missing"

        with self.assertRaises(FileNotFoundError):
            organize_jpg_files(
                invalid_source, self.destination
            )

    def test_same_source_and_destination(self):
        with self.assertRaises(ValueError):
            organize_jpg_files(
                self.source, self.source
            )


if __name__ == "__main__":
    unittest.main()