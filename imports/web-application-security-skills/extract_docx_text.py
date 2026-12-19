import sys
import xml.etree.ElementTree as ET

ns = {
    'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
}

def extract(path):
    tree = ET.parse(path)
    root = tree.getroot()
    body = root.find('w:body', ns)
    out = []

    def walk(el, depth=0):
        tag = el.tag.split('}')[-1]
        if tag == 'p':
            texts = []
            style = None
            pPr = el.find('w:pPr', ns)
            if pPr is not None:
                pStyle = pPr.find('w:pStyle', ns)
                if pStyle is not None:
                    style = pStyle.get('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}val')
                numPr = pPr.find('w:numPr', ns)
                if numPr is not None:
                    texts.append('[LIST-ITEM]')
            for t in el.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t'):
                texts.append(t.text or '')
            line = ''.join(texts)
            prefix = f'[{style}] ' if style else ''
            out.append(prefix + line)
        elif tag == 'tbl':
            out.append('--- TABLE START ---')
            for row in el.findall('w:tr', ns):
                cells = []
                for cell in row.findall('w:tc', ns):
                    cell_text = []
                    for t in cell.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t'):
                        cell_text.append(t.text or '')
                    cells.append(''.join(cell_text))
                out.append(' | '.join(cells))
            out.append('--- TABLE END ---')
        elif tag == 'sectPr':
            pass
        else:
            for child in el:
                walk(child, depth+1)

    for child in body:
        walk(child)

    return '\n'.join(out)

if __name__ == '__main__':
    print(extract(sys.argv[1]))
