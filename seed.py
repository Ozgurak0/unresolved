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
        records = json.loads((ROOT / 'data' / 'seed.json').read_text(encoding='utf-8'))
        if conn.execute('SELECT COUNT(*) FROM icerik').fetchone()[0] == 0:
            conn.executemany('INSERT INTO icerik (baslik,aciklama,bilgi,durum,detay,kaynak,gorsel) VALUES (?,?,?,?,?,?,?)', records)
        else:
            # Only update unedited original seed records: preserve user-added and edited records.
            legacy = json.loads((ROOT / 'data' / 'legacy_details.json').read_text(encoding='utf-8'))
            for title, _, _, _, detail, source, _ in records:
                previous = legacy.get(title, [])
                if isinstance(previous, dict):
                    previous = [previous]
                for prior in previous:
                    conn.execute('UPDATE icerik SET detay=?, kaynak=? WHERE baslik=? AND detay=? AND kaynak=?',
                                 (detail, source, title, prior['detay'], prior['kaynak']))
            # Add newly introduced archive records, without overwriting any user record.
            titles = {row[0] for row in conn.execute('SELECT baslik FROM icerik')}
            missing = [record for record in records if record[0] not in titles]
            conn.executemany('INSERT INTO icerik (baslik,aciklama,bilgi,durum,detay,kaynak,gorsel) VALUES (?,?,?,?,?,?,?)', missing)

if __name__ == '__main__':
    initialize()
    print('SQLite veritabanı hazır:', DB)
