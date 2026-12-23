import sqlite3
import tempfile
import unittest
from pathlib import Path
from radar import store, parse

class PersistenceTest(unittest.TestCase):
    def test_restart(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "radar.sqlite"
            entry = {"title": "Example", "url": "https://example.org/news"}
            with sqlite3.connect(path) as db:
                self.assertEqual(list(store(db, [entry])), [entry])
            db.close()
            with sqlite3.connect(path) as db:
                self.assertEqual(list(store(db, [entry])), [])
            db.close()

    def test_fragment_dedup(self):
        with sqlite3.connect(":memory:") as db:
            entries = [{"title": "A", "url": "https://example.org/a#one"},
                       {"title": "B", "url": "https://example.org/a#two"}]
            self.assertEqual(list(store(db, entries)), entries[:1])

    def test_missing_fields(self):
        self.assertEqual(list(parse(b"<rss><channel><item><title>A</title></item></channel></rss>")), [])
