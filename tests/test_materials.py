"""检查交接资料能否按约定读取。"""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def load(name):
    """逐行读取 UTF-8 资料，避免把行号同业务主键混用。"""
    return [
        json.loads(line)
        for line in (ROOT / "materials" / f"{name}.jsonl").read_text(
            encoding="utf-8"
        ).splitlines()
    ]


class MaterialTest(unittest.TestCase):
    def test_columns_and_ids(self):
        for name, columns in EXPECTED.items():
            with self.subTest(file=name):
                rows = load(name)
                self.assertTrue(rows)
                self.assertTrue(all(set(row) == set(columns) for row in rows))
                keys = [row["id"] for row in rows]
                self.assertTrue(all(isinstance(key, str) and key for key in keys))
                self.assertEqual(len(keys), len(set(keys)))

    def test_references(self):
        for name, column, other, multiple, index in REFERENCES:
            with self.subTest(file=name, column=column, target=other):
                valid = {row["id"] for row in load(other)}
                for row in load(name):
                    value = row[column]
                    if value is None:
                        continue
                    for reference in value if multiple else [value]:
                        self.assertIn(reference if index is None else reference[index], valid)

    def test_record_passages_are_addressable(self):
        valid = {(item["id"], key) for item in load("records")
                 for key, access, text in item["passages"] if text and access in {"public", "internal"}}
        for item in load("curation"):
            self.assertTrue(all(tuple(pair) in valid for pair in item["evidence"]))


EXPECTED = {'objects': ['id', 'title', 'alias', 'edition', 'parts'], 'participants': ['id', 'label', 'aliases', 'role'], 'records': ['id', 'kind', 'date', 'author', 'passages'], 'curation': ['id', 'date', 'kind', 'object', 'evidence', 'text'], 'label_stock': ['id', 'name', 'max_columns', 'priority']}

REFERENCES = [('records', 'author', 'participants', False, None), ('curation', 'object', 'objects', False, None), ('curation', 'evidence', 'records', True, 0)]
