"""Başlangıç verilerini yalnızca ilk kurulumda oluşturur."""
import sqlite3
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
DB = ROOT / 'data' / 'site.db'

def initialize(db_path=DB):
    path = Path(db_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(path) as conn:
        conn.executescript((ROOT / 'schema.sql').read_text(encoding='utf-8'))
        if conn.execute('SELECT COUNT(*) FROM icerik').fetchone()[0] == 0:
            records = json.loads((ROOT / 'data' / 'seed.json').read_text(encoding='utf-8'))
            conn.executemany('INSERT INTO icerik (baslik,aciklama,bilgi,durum,detay,kaynak,gorsel) VALUES (?,?,?,?,?,?,?)', records)

if __name__ == '__main__':
    initialize()
    print('SQLite veritabanı hazır:', DB)
