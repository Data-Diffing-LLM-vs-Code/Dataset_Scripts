from lxml import etree
from pathlib import Path

folder = Path("samples/preprocessing/source")
converted_folder = Path("samples/preprocessing/converted")

files=list(folder.iterdir())
files.sort()

def sort_key(elem):
    return elem.tag

def has_text_content(elem):
    if elem.text and elem.text.strip():
        return True

    for child in elem:
        if child.tail and child.tail.strip():
            return True

    return False

def sort_xml_elements(elem):
    if not has_text_content(elem):
        elem[:] = sorted(elem, key=sort_key)

    for child in elem:
        if child.text and child.text.strip():
            continue
        sort_xml_elements(child)

def indent_xml(elem, level=0):
    if has_text_content(elem):
        return

    if len(elem):
        elem.text = "\n" + "    " * (level + 1)
        for child in elem:
            indent_xml(child, level + 1)
            child.tail = "\n" + "    " * (level + 1)
        elem[-1].tail = "\n" + "    " * level

for file in files:
    print(file)

    new_file_name = converted_folder / f"{file.stem}.xml"

    try:
        with open (file, "r") as f:
            xml=f.read()

        root = etree.fromstring(xml.encode("UTF-8"), etree.XMLParser(remove_blank_text=False, remove_comments=True))
        sort_xml_elements(root)

        indent_xml(root)
        tree = root.getroottree()

        print(new_file_name)
        with open(new_file_name, "wb") as f:
            tree.write_c14n(
                f,
                with_comments=False,
                exclusive=False,
            )

        #file.unlink()
    except Exception as e:
        print(f"Error processing file {file}: {e}")
        new_file_name.unlink(missing_ok=True)