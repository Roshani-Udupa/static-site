import unittest
from text_to_textnode import text_to_textnode
from textnode import TextType, TextNode

class TestTextToTextNode(unittest.TestCase):
    def test_text_to_textnode1(self):
        text = "This is **bold** text with an ![image](https://i.imgur.com/zjjcJKZ.png) and a [link](https://www.google.com)"
        node = text_to_textnode(text)
        self.assertListEqual([TextNode("This is ", TextType.TEXT), 
                              TextNode("bold", TextType.BOLD),
                                TextNode(" text with an ", TextType.TEXT), 
                                TextNode("image", TextType.IMAGES, "https://i.imgur.com/zjjcJKZ.png"), 
                                TextNode(" and a ", TextType.TEXT), 
                                TextNode("link", TextType.LINK, "https://www.google.com")],node)

    def test_text_to_textnode2(self):
        text = "This is _italic_ text with `code` region"
        node = text_to_textnode(text)
        self.assertListEqual([TextNode("This is ", TextType.TEXT), 
                              TextNode("italic", TextType.ITALIC),
                                TextNode(" text with ", TextType.TEXT), 
                                TextNode("code", TextType.CODE), 
                                TextNode(" region", TextType.TEXT)],node)

    def test_text_to_textnode3(self):
        text = "This is a normal text without any markdown"
        node = text_to_textnode(text)
        self.assertListEqual([TextNode("This is a normal text without any markdown", TextType.TEXT)], node)

if __name__ == "__main__":
    unittest.main()
 