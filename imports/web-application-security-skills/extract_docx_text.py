#!/usr/bin/env python3
"""Extract paragraphs and tables from a .docx file using the standard library."""
import sys
import xml.etree.ElementTree as ET

NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}

def extract(path: str) -> str:
    tree = ET.parse(path)
    body = tree.getroot().find("w:body", NS)
    if body is None:
        return ""
    out = []
    def walk(el):
        tag = el.tag.split("}")[-1]
        if tag == "p":
            text = "".join(t.text or "" for t in el.iter("{%s}t" % NS["w"]))
            if text:
                out.append(text)
        elif tag == "tbl":
            out.append("--- TABLE ---")
            for row in el.findall("w:tr", NS):
                cells = []
                for cell in row.findall("w:tc", NS):
                    cells.append("".join(t.text or "" for t in cell.iter("{%s}t" % NS["w"])))
                out.append(" | ".join(cells))
            out.append("--- END TABLE ---")
        elif tag != "sectPr":
            for child in el:
                walk(child)
    for child in body:
        walk(child)
    return "\n".join(out)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: extract_docx_text.py <document.docx>")
    print(extract(sys.argv[1]))
