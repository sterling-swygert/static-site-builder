
import unittest

from textnode import TextNode, TextType
from htmlnode import LeafNode
from functions import *


class TestTextNode(unittest.TestCase):
    def test_bold(self):
        text_node = TextNode("emboldened!", "bold_text")
        leaf_node = text_node_to_html_node(text_node=text_node)
        self.assertEqual(leaf_node.tag, "b")
        self.assertEqual(leaf_node.value, "emboldened!")
        self.assertEqual(leaf_node.to_html(), "<b>emboldened!</b>")
        
    def test_italics(self):
        text_node = TextNode("emphasized", "italic_text")
        leaf_node = text_node_to_html_node(text_node=text_node)
        self.assertEqual(leaf_node.tag, "i")
        self.assertEqual(leaf_node.value, "emphasized")
        self.assertEqual(leaf_node.to_html(), "<i>emphasized</i>")
        
    def test_raw_text(self):
        text_node = TextNode("The Usual", "text")
        leaf_node = text_node_to_html_node(text_node=text_node)
        self.assertEqual(leaf_node.tag, None)
        self.assertEqual(leaf_node.value, "The Usual")
        self.assertEqual(leaf_node.to_html(), "The Usual")
        
    def test_code(self):
        text_node = TextNode("root", "code_block")
        leaf_node = text_node_to_html_node(text_node=text_node)
        self.assertEqual(leaf_node.tag, "code")
        self.assertEqual(leaf_node.value, "root")
        self.assertEqual(leaf_node.to_html(), "<code>root</code>")
        
    def test_image(self):
        text_node = TextNode(text="A funny pic", text_type="image", url="https://www.reddit.com/media?url=https%3A%2F%2Fi.redd.it%2Fp0g4mcgaeiha1.png")
        leaf_node = text_node_to_html_node(text_node=text_node)
        self.assertEqual(leaf_node.tag, "img")
        self.assertEqual(leaf_node.value, "")
        self.assertEqual(leaf_node.to_html(), "<img src=\"https://www.reddit.com/media?url=https%3A%2F%2Fi.redd.it%2Fp0g4mcgaeiha1.png\" alt=\"A funny pic\"></img>")
        
    def test_link(self):
        text_node = TextNode(text="A funny pic", text_type="link", url="https://www.reddit.com/media?url=https%3A%2F%2Fi.redd.it%2Fp0g4mcgaeiha1.png")
        leaf_node = text_node_to_html_node(text_node=text_node)
        self.assertEqual(leaf_node.tag, "a")
        self.assertEqual(leaf_node.value, "A funny pic")
        self.assertEqual(leaf_node.to_html(), "<a href=\"https://www.reddit.com/media?url=https%3A%2F%2Fi.redd.it%2Fp0g4mcgaeiha1.png\">A funny pic</a>")
        
        
    def test_node_splitter_bold_in_raw(self):
        node = TextNode("This is text with a **bold** word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertEqual(len(new_nodes), 3)
        self.assertEqual(new_nodes[0].text_type, TextType.TEXT)
        self.assertEqual(new_nodes[0].text,"This is text with a ")
        self.assertEqual(new_nodes[1].text_type, TextType.BOLD)
        self.assertEqual(new_nodes[1].text,"bold")
        self.assertEqual(new_nodes[2].text_type, TextType.TEXT)
        self.assertEqual(new_nodes[2].text," word")
        
    def test_node_splitter_italic_in_raw(self):
        node = TextNode("This is text with an _italicized_ word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "_", TextType.ITALIC)
        self.assertEqual(len(new_nodes), 3)
        self.assertEqual(new_nodes[0].text_type, TextType.TEXT)
        self.assertEqual(new_nodes[0].text,"This is text with an ")
        self.assertEqual(new_nodes[1].text_type, TextType.ITALIC)
        self.assertEqual(new_nodes[1].text,"italicized")
        self.assertEqual(new_nodes[2].text_type, TextType.TEXT)
        self.assertEqual(new_nodes[2].text," word")
        
    def test_node_splitter_code_in_raw(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(len(new_nodes), 3)
        self.assertEqual(new_nodes[0].text_type, TextType.TEXT)
        self.assertEqual(new_nodes[0].text,"This is text with a ")
        self.assertEqual(new_nodes[1].text_type, TextType.CODE)
        self.assertEqual(new_nodes[1].text,"code block")
        self.assertEqual(new_nodes[2].text_type, TextType.TEXT)
        self.assertEqual(new_nodes[2].text," word")
        
        
    def test_node_splitter_bold_in_italics(self):
        node = TextNode("Now _This is italic text with a **bold** word_", TextType.TEXT)
        italic_nodes = split_nodes_delimiter([node], "_", TextType.ITALIC)
        bold_italics_nodes = split_nodes_delimiter(italic_nodes, "**", TextType.BOLD)
        self.assertEqual(len(bold_italics_nodes), 4)
        self.assertEqual(bold_italics_nodes[0].text_type, TextType.TEXT)
        self.assertEqual(bold_italics_nodes[0].text,"Now ")
        self.assertEqual(bold_italics_nodes[1].text_type, TextType.ITALIC)
        self.assertEqual(bold_italics_nodes[1].text,"This is italic text with a ")
        self.assertEqual(bold_italics_nodes[2].text_type, TextType.BOLD)
        self.assertEqual(bold_italics_nodes[2].text,"bold")
        self.assertEqual(bold_italics_nodes[3].text_type, TextType.ITALIC)
        self.assertEqual(bold_italics_nodes[3].text," word")
        
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)
    
    def test_extract_markdown_images_only_link(self):
        matches = extract_markdown_images(
            "This is text with an [link](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([], matches)
        
    def test_extract_markdown_images_with_additional_link(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and a [link](https://google.com)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)
        
    def test_extract_markdown_link(self):
        matches = extract_markdown_links(
            "This is text with an [link](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("link", "https://i.imgur.com/zjjcJKZ.png")], matches)
    
    def test_extract_markdown_link_with_image(self):
        matches = extract_markdown_links(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([], matches)
    
        