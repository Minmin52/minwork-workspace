"""Read workbook cells without running macros or editing the original."""
from pathlib import Path
import posixpath
import re
import zipfile
from xml.etree import ElementTree as ET

SML = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
REL_ID = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"


def read_workbook(path, only_sheet=None):
    with zipfile.ZipFile(path) as package:
        book = ET.fromstring(package.read("xl/workbook.xml"))
        relationships = {
            item.get("Id"): item.get("Target")
            for item in ET.fromstring(package.read("xl/_rels/workbook.xml.rels"))
        }
        shared = []
        if "xl/sharedStrings.xml" in package.namelist():
            strings = ET.fromstring(package.read("xl/sharedStrings.xml"))
            for item in strings.iter(SML + "si"):
                shared.append("".join(node.text or "" for node in item.iter(SML + "t")))
        result = {}
        for s in book.iter(SML + "sheet"):
            if only_sheet and s.get('name') != only_sheet:
                continue
            filename = relationships[s.get(REL_ID)]
            if filename.startswith("/"):
                filename = filename[1:]
            else:
                filename = posixpath.normpath(posixpath.join("xl", filename))
            cells = {}
            for cell in ET.fromstring(package.read(filename)).iter(SML + "c"):
                v = cell.findtext(SML + "v")
                if cell.get("t") == "s" and v is not None:
                    v = shared[int(v)]
                if cell.get("t") == "inlineStr":
                    v = "".join(x.text or "" for x in cell.iter(SML + "t"))
                f = cell.findtext(SML + "f")
                if v not in (None, "") or f is not None:
                    cells[cell.get("r")] = {"value": v, "formula": f, "type": cell.get("t", "n")}
            result[s.get("name")] = {"state": s.get("state", "visible"), "cells": cells}
    return result


