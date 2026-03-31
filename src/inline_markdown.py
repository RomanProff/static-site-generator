import re
from textnode import TextNode, TextType, BlockType, text_node_to_html_node
from htmlnode import HTMLNode, LeafNode, ParentNode


def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        to_add = node.text.split(sep=delimiter)
        if len(to_add) % 2 != 1:
            raise Exception("No matching delimiter")
        for index in range(len(to_add)):
            if index % 2 == 0:
                if to_add[index] != "":
                    new_nodes.append(TextNode(to_add[index], TextType.TEXT))
            else:
                new_nodes.append(TextNode(to_add[index], text_type))
    return new_nodes


def extract_markdown_images(text):
    matches = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches

def extract_markdown_links(text):
    matches = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches


def split_nodes_image(old_nodes):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        remaining = node.text
        images = extract_markdown_images(remaining)
        if not images:
            new_nodes.append(node)
            continue
        for anchor, url in images:
            sections = remaining.split(f"![{anchor}]({url})", 1)
            if sections[0]:
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            new_nodes.append(TextNode(anchor, TextType.IMAGE, url))
            remaining = sections[1]
        if remaining:
            new_nodes.append(TextNode(remaining, TextType.TEXT))
    return new_nodes


def split_nodes_link(old_nodes):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        remaining = node.text
        links = extract_markdown_links(remaining)
        if not links:
            new_nodes.append(node)
            continue
        for anchor, url in links:
            sections = remaining.split(f"[{anchor}]({url})", 1)
            if sections[0]:
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            new_nodes.append(TextNode(anchor, TextType.LINK, url))
            remaining = sections[1]
        if remaining:
            new_nodes.append(TextNode(remaining, TextType.TEXT))
    return new_nodes


def text_to_textnodes(text):
    node = TextNode(text, TextType.TEXT)
    bold = split_nodes_delimiter([node], "**", TextType.BOLD)
    italic = split_nodes_delimiter(bold, "_", TextType.ITALIC)
    code = split_nodes_delimiter(italic, "`", TextType.CODE)
    image = split_nodes_image(code)
    return split_nodes_link(image)


def markdown_to_blocks(markdown):
    split_string = markdown.split(sep="\n\n")
    blocks = []
    for item in split_string:
        if item.strip() != "":
            blocks.append(item.strip())
    return blocks


def block_to_block_type(block):
    if re.match(r'^#{1,6} .+', block):
        return BlockType.HEADING
    if block.startswith("```\n") and block.endswith("```"):
        return BlockType.CODE
    lines = block.splitlines()
    if all(re.match(r'^> ?.*', line) for line in lines):
        return BlockType.QUOTE
    if all(re.match(r'^- .+', line) for line in lines):
        return BlockType.U_LIST
    if block.startswith("1. "):
        for i, line in enumerate(lines, start=1):
            if not re.match(rf'^{i}\. .+', line):
                return BlockType.PARAGRAPH
        return BlockType.O_LIST
    return BlockType.PARAGRAPH


def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    block_nodes = []
    for block in blocks:
        block_type = block_to_block_type(block)
        if block_type == BlockType.HEADING:
            level = len(block) - len(block.lstrip("#"))
            tag = "h" + str(level)
            block = block[level + 1:]
        elif block_type == BlockType.QUOTE:
            tag = "blockquote"
            lines = block.split("\n")
            stripped_lines = []
            for line in lines:
                stripped_lines.append(line[1:].strip())
            block = "\n".join(stripped_lines)
        elif block_type == BlockType.PARAGRAPH:
            tag = "p"
            block = block.replace("\n", " ")
        elif block_type == BlockType.CODE:
            tag = "pre"
        elif block_type == BlockType.U_LIST:
            tag = "ul"
        elif block_type == BlockType.O_LIST:
            tag = "ol"

        #if tag == "pre":
        #    block = block.lstrip("`\n")
        #    code_node = text_node_to_html_node(TextNode(block, TextType.CODE))
        #    children = [code_node]
        if tag == "pre":
            block = block[4:-3]
            text_child = LeafNode(None, block)
            code_node = ParentNode("code", [text_child])
            children = [code_node]
        elif tag == "ul" or tag == "ol":
            lines = block.split("\n")
            children = []
            for line in lines:
                line = line[line.index(" ") + 1:]
                children.append(ParentNode("li", text_to_children(line), props=None))
        else:
            children = text_to_children(block)
        htmlnode = ParentNode(tag, children, props=None)
        block_nodes.append(htmlnode)
    return ParentNode("div", block_nodes)


def text_to_children(text):
    children = []
    text_nodes = text_to_textnodes(text)
    for text_node in text_nodes:
        children.append(text_node_to_html_node(text_node))
    return children
