from textnode import TextNode
from htmlnode import HTMLNode, LeafNode, ParentNode

def text_node_to_html_node(text_node: TextNode):
    html_node = HTMLNode()
    if text_node.text_type == "text":
        html_node = LeafNode(value=text_node.text)
    elif text_node.text_type == "italic_text":
        html_node = LeafNode(tag="i", value=text_node.text)
    elif text_node.text_type == "bold_text":
        html_node = LeafNode(tag="b", value=text_node.text)
    elif text_node.text_type == "code":
        html_node = LeafNode(tag="code", value=text_node.text)
    elif text_node.text_type == "link":
        html_node = LeafNode(tag="a", value=text_node, props={"href": text_node.url})
    elif text_node.text_type == "image":
        html_node = LeafNode(tag="img", value="", props={"src": text_node.url, "alt": text_node.text})
    

if __name__ == '__main__':
    text_node = TextNode("hi", "link", "me.com")
    print(text_node)