from blocks import markdown_to_blocks, block_to_block_type, BlockType
from textnode import TextNode, TextType, text_node_to_html_node
from text_to_textnode import text_to_textnode

def block_to_heading_html(block):
    count = 0
    for char in block:
        if char == "#":
            count += 1
        else:
            break
    content = block[count:].strip()
    return f"<h{count}>{content}</h{count}>"

def block_to_quote_html(block):
    content = " ".join(
        line[1:].strip()
        for line in block.split("\n")
    )
    return f"<blockquote>{content}</blockquote>"

def block_to_unordered_list_html(block):
    items = block.split("\n")
    html = "<ul>"
    for item in items:
        content = item[2:].strip()
        html += f"<li>{content}</li>"
    html += "</ul>"
    return html

def block_to_ordered_list_html(block):
    items = block.split("\n")
    html = "<ol>"
    for item in items:
        content = item[3:].strip()
        html += f"<li>{content}</li>"
    html += "</ol>"
    return html

def inline_markdown_to_html(text):
    nodes = text_to_textnode(text)
    html = ""
    for node in nodes:
        html += text_node_to_html_node(node).to_html()
    return html


def markdown_to_html(markdown:str):
    blocks = markdown_to_blocks(markdown)
    html=""
    for block in blocks:
        block_type = block_to_block_type(block)
        if block_type == BlockType.HEADING:
            html += f"{block_to_heading_html(block)}"
        elif block_type == BlockType.QUOTE:
            html += f"{block_to_quote_html(block)}"
        elif block_type == BlockType.UNORDERED_LIST:
            html += f"{inline_markdown_to_html(block_to_unordered_list_html(block))}"
        elif block_type == BlockType.ORDERED_LIST:
            html += f"{inline_markdown_to_html(block_to_ordered_list_html(block))}"
        elif block_type == BlockType.CODE:
            content = block[4:-3]
            html += f"<pre><code>{content}</code></pre>"
        else:
            content = " ".join(block.split("\n"))
            html += f"<p>{inline_markdown_to_html(content)}</p>"    

    return f"<div>{html}</div>"