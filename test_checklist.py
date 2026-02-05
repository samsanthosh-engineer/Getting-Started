"""Tests for checklist_app data layer (load/save) and item logic."""

import json
import os
import tempfile
import unittest

from checklist_app import load_items, save_items


class TestLoadSave(unittest.TestCase):
    """Test persistent storage helpers."""

    def setUp(self):
        self.tmp = tempfile.NamedTemporaryFile(
            mode="w", suffix=".json", delete=False
        )
        self.tmp.close()
        self.path = self.tmp.name

    def tearDown(self):
        if os.path.exists(self.path):
            os.remove(self.path)

    def test_load_missing_file(self):
        os.remove(self.path)
        self.assertEqual(load_items(self.path), [])

    def test_save_and_load_round_trip(self):
        items = [
            {"text": "Buy milk", "done": False},
            {"text": "Write tests", "done": True},
        ]
        save_items(items, self.path)
        loaded = load_items(self.path)
        self.assertEqual(loaded, items)

    def test_save_creates_valid_json(self):
        items = [{"text": "Item 1", "done": False}]
        save_items(items, self.path)
        with open(self.path, "r", encoding="utf-8") as f:
            data = json.load(f)
        self.assertIsInstance(data, list)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["text"], "Item 1")

    def test_save_empty_list(self):
        save_items([], self.path)
        loaded = load_items(self.path)
        self.assertEqual(loaded, [])

    def test_unicode_text(self):
        items = [{"text": "Acheter du lait \u2714", "done": True}]
        save_items(items, self.path)
        loaded = load_items(self.path)
        self.assertEqual(loaded[0]["text"], "Acheter du lait \u2714")


if __name__ == "__main__":
    unittest.main()
