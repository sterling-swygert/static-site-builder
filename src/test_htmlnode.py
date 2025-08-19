import unittest

from htmlnode import HTMLNode, LeafNode, ParentNode

class TestHTMLNode(unittest.TestCase):
    def test_props_to_html(self):
        child_node = HTMLNode(tag="<p>", props={"child_key": "child_value"})
        node = HTMLNode(tag="<a>", value="something", children=[child_node], props={"parent_key1": "parent_value1", "parent_key2": "parent_value2"})
        props_as_html = node.props_to_html()
        self.assertEqual(props_as_html, " parent_key1=\"parent_value1\" parent_key2=\"parent_value2\"")
        
    def test_to_html(self):
        node = HTMLNode()
        with self.assertRaises(NotImplementedError) as context:
            node.to_html()
        self.assertEqual("The HTMLNode.to_html() method is not implented.", str(context.exception))
        
    def test_repr(self):
        node = HTMLNode(tag="some_tag", value="some_value", children=[HTMLNode()], props={"key_1": "val_1", "key_2": "val_2"})
        self.assertEqual(
            str(node),
            "HTMLNode(tag: some_tag, value: some_value, children: [HTMLNode(tag: None, value: None, children: None, props: None], props: {'key_1': 'val_1', 'key_2': 'val_2'}"
        )
        
class TestLeafNode(unittest.TestCase):
    def test_props_to_html(self):
        leaf_node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(leaf_node.to_html(), "<a href=\"https://www.google.com\">Click me!</a>")
    
    def test_to_html_no_value(self):
        leaf_node = LeafNode()
        with self.assertRaises(ValueError) as context:
            leaf_node.to_html()
        self.assertEqual("LeafNode must have a value.", str(context.exception))
        
    def test_repr(self):
        leaf_rep = LeafNode(tag="b", value="some text", props={"key": "value"}).__repr__()
        self.assertEqual(
            leaf_rep,
            "LeafNode(tag: b, value: some text, props: {'key': 'value'})"
        )
        
    def test_leaf_to_html_no_tag(self):
        leaf_node = LeafNode(None, "Hello, world!")
        self.assertEqual(leaf_node.to_html(), "Hello, world!")
        
class TestParentNode(unittest.TestCase):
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
        
    def test_to_html_no_tag(self):
        parent_node = ParentNode(tag=None, children=[HTMLNode()])
        with self.assertRaises(ValueError) as context:
            parent_node.to_html()
        self.assertEqual("ParentNode must have a tag.", str(context.exception))
        
    def test_to_html_no_children(self):
        parent_node = ParentNode(tag="a", children=None)
        with self.assertRaises(ValueError) as context:
            parent_node.to_html()
        self.assertEqual("ParentNode must have children.", str(context.exception))
        
if __name__ == "__main__":
    unittest.main()