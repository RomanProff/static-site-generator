from inline_markdown import *
from textnode import *
from htmlnode import *
import os

def extract_title(markdown):
    lines = markdown.split(sep="\n")
    for line in lines:
        if line.strip().startswith("# "):
            return line.strip()[2:]
    raise ValueError("No h1 header found in markdown")

def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(from_path, "r") as f:
        markdown = f.read()
    with open(template_path, "r") as f:
        template = f.read()
    html_string = markdown_to_html_node(markdown).to_html()
    title = extract_title(markdown)
    template = template.replace("{{ Title }}", title)
    template = template.replace("{{ Content }}", html_string)
    template = template.replace('href="/', 'href="' + basepath)
    template = template.replace('src="/', 'src="' + basepath)
    dest_dir = os.path.dirname(dest_path)
    if not os.path.exists(dest_dir):
        os.mkdir(dest_dir)
    with open(dest_path, "w") as f:
        f.write(template)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):    
    for item in os.listdir(dir_path_content):
        src_path = os.path.join(dir_path_content, item)
        dest_path = os.path.join(dest_dir_path, item)

        if os.path.isfile(src_path) and src_path.endswith(".md"):
            dest_path = dest_path.replace(".md", ".html")
            generate_page(src_path, template_path, dest_path, basepath)
        else:
            os.mkdir(dest_path)
            generate_pages_recursive(src_path, template_path, dest_path, basepath)
            '''
            with open(src_path, "r") as f:
                markdown = f.read()
            with open(template_path, "r") as f:
                template = f.read()
            html_string = markdown_to_html_node(markdown).to_html()
            title = extract_title(markdown)
            template = template.replace("{{ Title }}", title)
            template = template.replace("{{ Content }}", html_string)
            dest_path = dest_path.replace(".md", ".html")
            with open(dest_path, "w") as f:
                f.write(template)
        else:
            os.mkdir(dest_path)
            generate_pages_recursive(src_path, template_path, dest_path, basepath)
            '''
    


        