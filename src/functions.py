
import logging
from typing import List, Tuple
import regex as re
import time

from textnode import TextType, TextNode
from htmlnode import HTMLNode, LeafNode, ParentNode


def regex_with_escape(pattern: str) -> str:
    chars_need_escape = ".^$*+?()[{|"
    for char in chars_need_escape:
       if char in pattern:
           pattern = pattern.replace(char, "\\" + char)
    return pattern
            

def separate_delimited_text(text: str, delimiter: str) -> List[Tuple[str, str]]:
    escaped_delimiter = regex_with_escape(delimiter)
    list_of_text_with_bool = []
    remaining_text = text
    delimiter_pair_regex = f"(?<={escaped_delimiter})(.*?)(?={escaped_delimiter})"
    from_search = re.search(delimiter_pair_regex, remaining_text)
    while from_search and from_search.span()[1] != 0:
        start = from_search.span()[0]
        end = from_search.span()[1]
        raw_text = remaining_text[0: start - len(delimiter)]
        surrounded_text = remaining_text[start: end]
        if raw_text != "":
            list_of_text_with_bool.append((raw_text, False))
        list_of_text_with_bool.append((surrounded_text, True))
        remaining_text = remaining_text[end + len(delimiter):]
        from_search = re.search(delimiter_pair_regex, remaining_text)
    if remaining_text:
        list_of_text_with_bool.append((remaining_text, False))
    return list_of_text_with_bool


def text_node_to_html_node(text_node: TextNode):
    html_node = HTMLNode()
    if text_node.text_type == "text":
        html_node = LeafNode(value=text_node.text)
    elif text_node.text_type == "italic_text":
        html_node = LeafNode(tag="i", value=text_node.text)
    elif text_node.text_type == "bold_text":
        html_node = LeafNode(tag="b", value=text_node.text)
    elif text_node.text_type == "code_block":
        html_node = LeafNode(tag="code", value=text_node.text)
    elif text_node.text_type == "link":
        html_node = LeafNode(tag="a", value=text_node.text, props={"href": text_node.url})
    elif text_node.text_type == "image":
        html_node = LeafNode(tag="img", value="", props={"src": text_node.url, "alt": text_node.text})
    return html_node


def split_nodes_delimiter(old_nodes: List[TextNode], delimiter: str, text_type: TextType) -> List[TextNode]:
    new_nodes = []
    for node in old_nodes:
        node_text = node.text
        list_of_text_by_surrounded_status = separate_delimited_text(node_text, delimiter)
        for item in list_of_text_by_surrounded_status:
            if item[1]:
                new_node = TextNode(item[0], text_type)
            else:
                new_node = TextNode(item[0], node.text_type)
            new_nodes.append(new_node)
    return new_nodes


def extract_markdown_images(text: str) -> List[Tuple[str, str]]:
    return re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)


def extract_markdown_links(text: str) -> List[Tuple[str, str]]:
    return re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)


if __name__ == "__main__":
    node = TextNode("_This is italic text with a **bold** word_", TextType.TEXT)
    italic_nodes = split_nodes_delimiter([node], "_", TextType.ITALIC)
    print(italic_nodes)
    bold_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
    print(bold_nodes)
    image_text = "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
    link_text = "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
    extracted_images = extract_markdown_images(image_text)
    print(extracted_images)      
    extracted_images = extract_markdown_images(link_text)
    print(extracted_images)
    extracted_links = extract_markdown_links(image_text)
    print(extracted_links)      
    extracted_links = extract_markdown_links(link_text)
    print(extracted_links)
