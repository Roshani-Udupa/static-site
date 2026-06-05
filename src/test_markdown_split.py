from markdown_split import split_nodes_delimiter
from textnode import TextNode, TextType
import unittest
class TestMarkdownSplit(unittest.TestCase):
    def test_split_nodes_delimiter(self):
        nodes = [TextNode("This is **bold** text", TextType.TEXT)]
        res = split_nodes_delimiter(nodes, "**", TextType.BOLD)
        self.assertEqual(len(res), 3)
        self.assertEqual(res[0].text, "This is ")
        self.assertEqual(res[0].text_type, TextType.TEXT)
        self.assertEqual(res[1].text, "bold")
        self.assertEqual(res[1].text_type, TextType.BOLD)
        self.assertEqual(res[2].text, " text")
        self.assertEqual(res[2].text_type, TextType.TEXT)

    def test_split_nodes_delimiter2(self):
        nodes = [TextNode("This is `code` region", TextType.TEXT)]
        res = split_nodes_delimiter(nodes, "`", TextType.CODE)
        self.assertEqual(len(res), 3)
        self.assertEqual(res[0].text, "This is ")
        self.assertEqual(res[0].text_type, TextType.TEXT)
        self.assertEqual(res[1].text, "code")
        self.assertEqual(res[1].text_type, TextType.CODE)
        self.assertEqual(res[2].text, " region")
        self.assertEqual(res[2].text_type, TextType.TEXT)   


    def test_split_nodes_italic(self):
        nodes = [TextNode("This is *italic* text", TextType.TEXT)]
        res = split_nodes_delimiter(nodes, "*", TextType.ITALIC)
        self.assertEqual(len(res), 3)
        self.assertEqual(res[0].text, "This is ")
        self.assertEqual(res[0].text_type, TextType.TEXT)
        self.assertEqual(res[1].text, "italic")
        self.assertEqual(res[1].text_type, TextType.ITALIC)
        self.assertEqual(res[2].text, " text")
        self.assertEqual(res[2].text_type, TextType.TEXT)
    

    def test_split_nodes_delimiter_invalid(self):
        nodes = [TextNode("This is **bold** text**", TextType.TEXT)]
        with self.assertRaises(Exception) as context:
            res = split_nodes_delimiter(nodes, "**", TextType.BOLD)
        self.assertEqual(str(context.exception), "Invalid markdown: This is **bold** text**")
    

if __name__ == "__main__":
    unittest.main()
