"""Minimal RSS/Atom monitor with persistent deduplication."""
import argparse, hashlib, json, sqlite3, urllib.request, urllib.parse, xml.etree.ElementTree as ET

def parse(data):
    root = ET.fromstring(data)
    for item in root.findall('.//item') + root.findall('.//{*}entry'):
        def field(name):
            node = item.find(name)
            if node is None: node = item.find('{*}'+name)
            return (node.text or node.get('href','')).strip() if node is not None else ''
        title, link = field('title'), field('link')
        if title and link: yield {'title':title,'url':link}

def store(db, entries):
    db.execute('CREATE TABLE IF NOT EXISTS seen (id TEXT PRIMARY KEY)')
    for entry in entries:
        url = urllib.parse.urldefrag(entry['url'])[0]
        key = hashlib.sha256(url.encode()).hexdigest()
        with db:
            cur = db.execute('INSERT OR IGNORE INTO seen VALUES (?)',(key,))
        if cur.rowcount: yield entry

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('feeds',nargs='+'); p.add_argument('--db',default='radar.sqlite'); args=p.parse_args()
    failed=False
    with sqlite3.connect(args.db) as db:
        for url in args.feeds:
            try:
                if urllib.parse.urlsplit(url).scheme not in ('http','https'): raise ValueError('HTTP(S) required')
                with urllib.request.urlopen(url,timeout=15) as response:
                    data=response.read(2_000_001)
                if len(data)>2_000_000: raise ValueError('Feed too large')
                if b'<!DOCTYPE' in data.upper(): raise ValueError('DTD not supported')
                for entry in store(db,parse(data)): print(json.dumps(entry,ensure_ascii=False),flush=True)
            except Exception as exc:
                import sys
                print(f'Feed failed: {url}: {exc}',file=sys.stderr); failed=True
    return int(failed)
if __name__=='__main__': raise SystemExit(main())
