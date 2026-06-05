import unittest
from blocks import markdown_to_blocks, block_to_block_type, BlockType

class TestMarkdownToHTML(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_markdown_to_blocks_newlines(self):
        md = """
This is **bolded** paragraph




This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )


class TestBlockToBlockType(unittest.TestCase):
    def test_block_to_block_type1(self):
        self.assertEqual(block_to_block_type("# Heading"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("## Heading 2"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("###### Heading 6"), BlockType.HEADING)
        with self.assertRaises(ValueError):
            block_to_block_type("####### Invalid heading")
    
    def test_block_to_block_type2(self):
        self.assertEqual(block_to_block_type("> Quote"), BlockType.QUOTE)
    
    def test_block_to_block_type3(self):
        self.assertEqual(block_to_block_type("- List item\n- Another item"), BlockType.UNORDERED_LIST)
    
    def test_block_to_block_type4(self):
        self.assertEqual(block_to_block_type("1. List item\n2. Another item"), BlockType.ORDERED_LIST)
    
    def test_block_to_block_type5(self):
        self.assertEqual(block_to_block_type("```code```"), BlockType.CODE)
    
    def test_block_to_block_type6(self):
        self.assertEqual(block_to_block_type("Just a paragraph"), BlockType.PARAGRAPH)
        

if __name__ == "__main__":
    unittest.main()
