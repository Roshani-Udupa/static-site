import os
import re
from markdown_to_html import markdown_to_html
def delete_dir(path):
    if not os.path.exists(path):
        return

    for item in os.listdir(path):
        item_path = os.path.join(path, item)

        if os.path.isdir(item_path):
            delete_dir(item_path)
        else:
            os.remove(item_path)

    os.rmdir(path)


def copy_src_to_dest(src, dest):
    if os.path.exists(dest):
        delete_dir(dest)

    os.makedirs(dest)

   
    for item in os.listdir(src):
        src_path = os.path.join(src, item)
        dest_path = os.path.join(dest, item)

        if os.path.isdir(src_path):
            copy_src_to_dest(src_path, dest_path)
        else:
            with open(src_path, "rb") as fsrc:
                with open(dest_path, "wb") as fdst:
                    fdst.write(fsrc.read())

def extract_title(markdown):
    for line in markdown.split("\n"):
        if line.startswith("# "):
            return line[2:].strip()

    raise Exception("Title not found in markdown")


def generate_page(from_path, template_path, dest_path, basepath):
    print(
        f"Generating page from {from_path} to {dest_path} using {template_path}"
    )

    with open(from_path, "r", encoding="utf-8") as f:
        cont = f.read()

    with open(template_path, "r", encoding="utf-8") as f:
        temp = f.read()

    html = markdown_to_html(cont)
    title = extract_title(cont)

    page = (
    temp
    .replace("{{ Title }}", title)
    .replace("{{ Content }}", html)
)

    page = page.replace('href="/', f'href="{basepath}')
    page = page.replace('src="/', f'src="{basepath}')

    parent_dir = os.path.dirname(dest_path)
    if parent_dir and not os.path.exists(parent_dir):
        os.makedirs(parent_dir)

    with open(dest_path, "w", encoding="utf-8") as f:
        f.write(page)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    for item in os.listdir(dir_path_content):
        content_path = os.path.join(dir_path_content, item)

        if os.path.isdir(content_path):
            new_dest_dir = os.path.join(dest_dir_path, item)

            generate_pages_recursive(
                content_path,
                template_path,
                new_dest_dir,
                basepath,
            )

        elif item.endswith(".md"):
            dest_file = os.path.join(
                dest_dir_path,
                item.replace(".md", ".html"),
            )

            generate_page(
                content_path,
                template_path,
                dest_file,
                basepath
            )