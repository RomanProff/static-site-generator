import unittest

from htmlnode import HTMLNode, LeafNode, ParentNode


class TestHTMLNode(unittest.TestCase):
    def has_link(self):
        node = HTMLNode(props={"href": "https://www.google.com", "target": "_blank"}),
        self.assertEqual(node.props_to_html(), '" href="https://www.google.com" target="_blank"')


    def no_props(self):
        node = HTMLNode("h1", "This is text"),
        self.assertEqual(node.props_to_html(), "")

    def empty_props(self):
        node = HTMLNode("h1", "This is text", props={}),
        self.assertEqual(node.props_to_html(), {})

    
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_a(self):
        node = LeafNode("a", "Hello", props={"href": "https://www.google.com"})
        self.assertEqual(node.to_html(), "<a href=https://www.google.com>Hello</a>")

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