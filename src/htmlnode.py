
from typing import List, Dict, Any

class HTMLNode(object):
    def __init__(self, tag: str = None, value: str = None, children: List[Any] = None, props: Dict[str, str] = None):
        self.tag = tag
        self.value = value 
        self.children = children
        self.props = props
        
    def __repr__(self):
        return f"HTMLNode(tag: {self.tag}, value: {self.value}, children: {self.children}, props: {self.props}" 
        
    def to_html(self):
        raise NotImplementedError("The HTMLNode.to_html() method is not implented.")
    
    def props_to_html(self):
        props_string = ""
        if self.props:
            props_string += " " + " ".join([f"{k}=\"{v}\"" for k, v in self.props.items()])
        return props_string
    
class LeafNode(HTMLNode):
    def __init__(self, tag: str = None, value: str = None, props: Dict[str, str] = None):
         super(LeafNode, self).__init__(tag=tag, value=value, props=props)
         
    def __repr__(self):
        return f"LeafNode(tag: {self.tag}, value: {self.value}, props: {self.props})" 
         
    def to_html(self):
        if self.value is None:
            raise ValueError("LeafNode must have a value.")
        elif self.tag:
            return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"
        else:
            return self.value
        
class ParentNode(HTMLNode):
    def __init__(self, tag: str, children: List[HTMLNode], props: Dict[str, str] = None):
         super(ParentNode, self).__init__(tag=tag, children=children, props=props)
         
    def __repr__(self):
        return f"ParentNode(tag: {self.tag}, children: {self.children}, props: {self.props})" 
    
    def to_html(self):
        if self.tag is None:
            raise ValueError("ParentNode must have a tag.") 
        elif self.children is None:
            raise ValueError("ParentNode must have children.")
        else:
            return f"<{self.tag}{self.props_to_html()}>{''.join([child.to_html() for child in self.children])}</{self.tag}>"
        
    
if __name__ == "__main__":
    node = HTMLNode(tag="some_tag", value="some_value", children=[HTMLNode()], props={"key_1": "val_1", "key_2": "val_2"})
    print(node)
    print(node.props_to_html())
    
    print(LeafNode("a", "Click me!", {"href": "https://www.google.com"}).to_html())