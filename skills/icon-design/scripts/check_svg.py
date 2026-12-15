"""Basic local SVG checks for editable icon assets. Not a general sanitizer."""
import math
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET


def check(path):
    raw = Path(path).read_text(encoding="utf-8")
    if re.search(r'<!DOCTYPE|<!ENTITY|<\?xml-stylesheet', raw, re.I):
        raise ValueError("Unsupported external declarations")
    root = ET.fromstring(raw)
    if root.tag != "{http://www.w3.org/2000/svg}svg":
        raise ValueError("Expected standalone SVG")
    box = [float(x) for x in root.get("viewBox", "").replace(",", " ").split()]
    if len(box) != 4 or not all(map(math.isfinite,box)) or min(box[2:]) <= 0:
        raise ValueError("Provide a finite positive viewBox")
    ids, refs = set(), set()
    shapes = 0
    for node in root.iter():
        tag = node.tag.split("}")[-1]
        if tag in ("script","image","foreignObject","style","iframe"):
            raise ValueError("Inspect unsupported element: "+tag)
        if tag in ("path","rect","circle","ellipse","polygon","polyline","line"):
            shapes += 1
        if "id" in node.attrib:
            key = node.attrib["id"]
            if not key.strip() or key in ids:
                raise ValueError("Invalid or repeated ID")
            ids.add(key)
        for key,v in node.attrib.items():
            attr = key.split("}")[-1].lower()
            if attr.startswith("on"):
                raise ValueError("Event handler")
            for uri in ([v] if attr == "href" else []) + re.findall(r'url\(([^)]+)\)',v,re.I):
                uri = uri.strip(" ' \"")
                if not uri.startswith("#"):
                    raise ValueError("External resource")
                refs.add(uri[1:])
    if not shapes or refs - ids:
        raise ValueError("Missing geometry or unresolved references")
    return box, ids


if __name__ == "__main__":
    try:
        box, ids = check(sys.argv[1])
        print("viewBox", box, "layers", sorted(ids))
    except (ValueError, IndexError, OSError, ET.ParseError) as error:
        raise SystemExit(str(error))
