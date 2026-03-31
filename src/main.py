from textnode import TextNode, TextType
from copy_function import copy_static_to_public, copy_contents
from generate_page import *

def main():
    '''
    node = TextNode("Some sample text", TextType.BOLD, "boot.dev")
    print(node)
    copy_static_to_public("static", "public")
    to_convert = [
        "content/blog/glorfindel/index.md",
        "content/blog/tom/index.md",
        "content/blog/majesty/index.md",
        "content/contact/index.md"
    ]
    for source in to_convert:
        destination = source.replace("content/", "public/").replace(".md", ".html")
        generate_page(source, "template.html", destination)
    
    generate_page("content/index.md", "template.html", "public/index.html")
    '''
    copy_static_to_public("static", "public")
    generate_pages_recursive("content", "template.html", "public")

if __name__ == "__main__":
    main()