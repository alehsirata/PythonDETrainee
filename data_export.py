import json
import xml.etree.ElementTree as e
from typing import Dict, List, Any

class JsonExporter:
    def export(self, data: Dict[str, List[Dict[str, Any]]], filename: str):
        with open(filename, 'w', encoding='utf-8') as file:
            json.dump(data, file, indent=4, ensure_ascii=False, default=str)

class XmlExporter:
    def export(self, data: Dict[str, List[Dict[str, Any]]], filename: str):
        root = e.Element("report")

        for query, rows in data.items():
            section = e.SubElement(root, query)
            for row in rows:
                item = e.SubElement(section, "row")
                for key, value in row.items():
                    child = e.SubElement(item, str(key))
                    child.text = str(value)

        tree = e.ElementTree(root)
        tree.write(filename, encoding='utf-8', xml_declaration=True)