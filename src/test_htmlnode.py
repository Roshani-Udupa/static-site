import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode

class TestHTMLNode(unittest.TestCase):
    def test_eq(self):
        node = HTMLNode("div",None, [], {"class": "container"})
        node2 = HTMLNode("div",None, [], {"class": "container"})
        self.assertEqual(node, node2)

    def test_to_html(self):
        node = HTMLNode("div",None, [], {"class": "container"})
        with self.assertRaises(NotImplementedError):
            node.to_html()
    
    def test_props_to_html(self):
        node = HTMLNode("div",None, [], {"class": "container", "id": "main"})
        self.assertEqual(' class="container" id="main"', node.props_to_html())

    def test_repr(self):
        node = HTMLNode("div",None, [], {"class": "container"})
        self.assertEqual(
            "HTMLNode(div, None, [], {'class': 'container'})", repr(node)
        )


class TestLeafNode(unittest.TestCase):
    def test_eq(self):
        node = LeafNode("p", "This is a paragraph", {"class": "text"})
        node2 = LeafNode("p", "This is a paragraph", {"class": "text"})
        self.assertEqual(node, node2)

    def test_to_html(self):
        node = LeafNode("p", "This is a paragraph", {"class": "text"})
        self.assertEqual('<p class="text">This is a paragraph</p>', node.to_html())
        node2 = LeafNode(None, "This is a text node", None)
        self.assertEqual("This is a text node", node2.to_html())
        node3 = LeafNode("p", None, None)
        with self.assertRaises(ValueError):
            node3.to_html()

    def test_repr(self):
        node = LeafNode("p", "This is a paragraph", {"class": "text"})
        self.assertEqual(
            "LeafNode(p, This is a paragraph, {'class': 'text'})", repr(node)
        )


class TestParentNode(unittest.TestCase):
    def test_eq(self):
        child1 = LeafNode("p", "This is a paragraph", {"class": "text"})
        child2 = LeafNode("p", "This is another paragraph", {"class": "text"})
        node = ParentNode("div", [child1, child2], {"class": "container"})
        node2 = ParentNode("div", [child1, child2], {"class": "container"})
        self.assertEqual(node, node2)
        
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )
    
if __name__ == "__main__":
    unittest.main()