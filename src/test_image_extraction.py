from image_extraction import extract_markdown_images, extract_markdown_links, split_nodes_image, split_nodes_link
from textnode import TextNode, TextType 
import unittest

class TestImageExtraction(unittest.TestCase):
    def test_extract_markdown_images(self):
        text = "This is an image ![alt text](https://www.example.com/image.jpg) in markdown"
        res = extract_markdown_images(text)
        self.assertEqual(res, [("alt text", "https://www.example.com/image.jpg")])

    def test_extract_markdown_links(self):
        text = "This is a link [Google](https://www.google.com) in markdown"
        res = extract_markdown_links(text)
        self.assertEqual(res, [("Google", "https://www.google.com")])


class TestSplitNodesImage(unittest.TestCase):
    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGES, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second image", TextType.IMAGES, "https://i.imgur.com/3elNhQu.png"
                ),
            ],
            new_nodes,
        )


class TestSplitNodesLink(unittest.TestCase):
    def test_split_nodes_link(self):
        node = TextNode(
            "This is text with a [link](https://www.google.com) and another [second link](https://www.example.com)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://www.google.com"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second link", TextType.LINK, "https://www.example.com"
                ),
            ],
            new_nodes,
        )

if __name__ == "__main__":
    unittest.main()