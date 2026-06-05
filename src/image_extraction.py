import re

from openai import images
from textnode import TextNode, TextType

def extract_markdown_images(text)->list[tuple[str,str]]:
    res = re.findall(r"!\[([^\]]*)\]\(([^)]+)\)", text)
    return res

def extract_markdown_links(text)->list[tuple[str,str]]:
    res = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return res

def split_nodes_image(old_nodes):
    new_nodes = []

    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        images = extract_markdown_images(node.text)

        if len(images) == 0:
            new_nodes.append(node)
            continue

        remaining_text = node.text

        for alt_text, url in images:
            image_md = f"![{alt_text}]({url})"

            parts = remaining_text.split(image_md, 1)

            if len(parts) != 2:
                raise ValueError("invalid markdown image")

            if parts[0]:
                new_nodes.append(
                    TextNode(parts[0], TextType.TEXT)
                )

            new_nodes.append(
                TextNode(alt_text, TextType.IMAGES, url)
            )

            remaining_text = parts[1]

        if remaining_text:
            new_nodes.append(
                TextNode(remaining_text, TextType.TEXT)
            )

    return new_nodes


def split_nodes_link(old_nodes):
    new_nodes = []

    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        links = extract_markdown_links(node.text)

        if len(links) == 0:
            new_nodes.append(node)
            continue

        remaining_text = node.text

        for link_text, url in links:
            link_md = f"[{link_text}]({url})"

            parts = remaining_text.split(link_md, 1)

            if len(parts) != 2:
                raise ValueError("invalid markdown link")

            if parts[0]:
                new_nodes.append(
                    TextNode(parts[0], TextType.TEXT)
                )

            new_nodes.append(
                TextNode(link_text, TextType.LINK, url)
            )

            remaining_text = parts[1]

        if remaining_text:
            new_nodes.append(
                TextNode(remaining_text, TextType.TEXT)
            )

    return new_nodes