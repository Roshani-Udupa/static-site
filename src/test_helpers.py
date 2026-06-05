from helpers import extract_title
import unittest

class TestExtractTitle(unittest.TestCase):
    def test_extract_title_success(self):
        markdown = "# My Title\n\nSome content here."
        self.assertEqual(extract_title(markdown), "My Title")

    def test_extract_title_no_title(self):
        markdown = "No title here, just content."
        with self.assertRaises(Exception) as context:
            extract_title(markdown)
        self.assertEqual(str(context.exception), "Title not found in markdown")
    
if __name__ == "__main__":
    unittest.main()