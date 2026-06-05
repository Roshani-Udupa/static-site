from textnode import TextNode, TextType

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    res = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            res.append(node)
            continue
        
        parts = node.text.split(delimiter)

        if len(parts)%2 == 0:
            raise Exception(f"Invalid markdown: {node.text}")
        
        for i, part in enumerate(parts):
            if part == "":
                continue
            if i%2 == 0:
                res.append(TextNode(part, TextType.TEXT))
            else:
                res.append(TextNode(part, text_type))
        
    return res