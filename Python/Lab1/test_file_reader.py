import unittest
from file_reader import read_text_file, FileMissingError, IsDirectoryError


class TestReadTextFile(unittest.TestCase):
    def test_read_existing_file(self):

        content = read_text_file("test1.txt")
        self.assertIsInstance(content, str)
        self.assertGreater(len(content), 0)

    def test_read_empty_file(self):

        content = read_text_file("test2.txt")
        self.assertEqual(content, "")

    def test_file_not_found(self):
        with self.assertRaises(FileMissingError):
            read_text_file("does_not_exist.txt")

    def test_is_directory(self):
        with self.assertRaises(IsDirectoryError):
            read_text_file(".")


if __name__ == "__main__":
    unittest.main(verbosity=2)
