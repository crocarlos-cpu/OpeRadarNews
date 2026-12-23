import unittest, sqlite3
from radar import parse, store
class RadarTest(unittest.TestCase):
    def test_rss(self):
        self.assertEqual(list(parse(b'<rss><channel><item><title>News</title><link>https://example.org/a</link></item></channel></rss>')),[{'title':'News','url':'https://example.org/a'}])
    def test_atom(self):
        self.assertEqual(len(list(parse(b'<feed xmlns="http://www.w3.org/2005/Atom"><entry><title>News</title><link href="https://example.org/a"/></entry></feed>'))),1)
    def test_dedup(self):
        with sqlite3.connect(':memory:') as db:
            e={'title':'News','url':'https://example.org/a'}
            self.assertEqual(list(store(db,[e,e])),[e]); self.assertEqual(list(store(db,[e])),[])
