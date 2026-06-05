class HTMLNode:
    def __init__(self, tag:str|None=None, value:str|None=None, children:list["HTMLNode"]|None=None, props:dict[str, str]|None=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props
    
    def __eq__(self, other):
        if not isinstance(other, HTMLNode):
            return False
        return self.tag == other.tag and self.value == other.value and self.children == other.children and self.props == other.props
    
    def to_html(self):
        raise NotImplementedError("to_html method not implemented")
    
    def props_to_html(self):
        if not self.props:
            return ""
        
        props_str=""

        for key, value in self.props.items():
            props_str += f' {key}="{value}"'
        
        return props_str
    
    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"


class LeafNode(HTMLNode):
    def __init__(self, tag:str|None, value:str=None, props:dict[str,str]|None=None):
        super().__init__(tag, value, None, props)
    
    def __eq__(self, other):
        if not isinstance(other, LeafNode):
            return False
        return self.tag == other.tag and self.value == other.value and self.props == other.props
    
    def to_html(self):
        if self.value is None:
            raise ValueError("LeafNode must have a value")
        
        if self.tag is None:
            return self.value

        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"
    
    def __repr__(self):
        return f"LeafNode({self.tag}, {self.value}, {self.props})"


class ParentNode(HTMLNode):
    
    def __init__(self, tag:str, children:list[HTMLNode], props:dict[str,str]|None=None):
        super().__init__(tag, None, children, props)
    
    def __eq__(self, other):
        if not isinstance(other, ParentNode):
            return False
        return self.tag == other.tag and self.children == other.children and self.props == other.props
    
    def to_html(self):
        if not self.tag:
            raise ValueError("ParentNode must have a tag")
        
        if not self.children:
            raise ValueError("ParentNode must have children")
        
        children_html = "".join(child.to_html() for child in self.children)
        return f"<{self.tag}{self.props_to_html()}>{children_html}</{self.tag}>"