from flask import Flask, render_template, jsonify, request, abort
from pathlib import Path
import sqlite3
from urllib.parse import urlparse
from seed import initialize, DB

def create_app(test_config=None):
    app = Flask(__name__)
    app.config.update(DATABASE=str(DB), MAX_CONTENT_LENGTH=16384)
    if test_config:
        app.config.update(test_config)
    initialize(app.config['DATABASE'])

    def connect():
        conn = sqlite3.connect(app.config['DATABASE'])
        conn.row_factory = sqlite3.Row
        return conn

    @app.route('/')
    def index():
        return render_template('index.html', active='index')

    @app.route('/icerikler')
    def icerikler():
        return render_template('icerikler.html', active='icerikler')

    @app.route('/ekle')
    def ekle():
        return render_template('ekle.html', active='ekle')

    @app.route('/hakkinda')
    def hakkinda():
        return render_template('hakkinda.html', active='hakkinda')

    @app.route('/gizem/<int:record_id>')
    def detail(record_id):
        with connect() as conn:
            record = conn.execute('SELECT id FROM icerik WHERE id=?', (record_id,)).fetchone()
        if not record:
            abort(404)
        return render_template('detay.html', active='icerikler', record_id=record_id)

    @app.get('/api/icerikler')
    def get_contents():
        with connect() as conn:
            rows = conn.execute('SELECT * FROM icerik ORDER BY id').fetchall()
        return jsonify([dict(row) for row in rows])

    @app.get('/api/icerikler/<int:record_id>')
    def get_content(record_id):
        with connect() as conn:
            row = conn.execute('SELECT * FROM icerik WHERE id=?', (record_id,)).fetchone()
        return (jsonify(dict(row)), 200) if row else (jsonify(hata='Gizem bulunamadı.'), 404)

    @app.post('/api/icerikler')
    def add_content():
        body = request.get_json(silent=True)
        if not isinstance(body, dict):
            return jsonify(hata='JSON biçiminde veri gönderin.'), 400
        def value(key, default=''):
            val = body.get(key, default)
            return val.strip() if isinstance(val, str) else ''
        title, desc, info = value('baslik'), value('aciklama'), value('bilgi')
        if not title:
            return jsonify(hata='Başlık boş bırakılamaz.'), 400
        if not desc or not info:
            return jsonify(hata='Açıklama ve kategori zorunludur.'), 400
        state, detail_text, source = value('durum','Araştırılıyor'), value('detay'), value('kaynak')
        if state not in ('Araştırılıyor','Çözülememiş','Kısmen açıklanmış','Efsane'):
            return jsonify(hata='Geçerli bir durum seçin.'), 400
        if len(title)>100 or len(desc)>500 or len(info)>80 or len(detail_text)>3000 or len(source)>500:
            return jsonify(hata='Alan uzunluğu sınırı aşıldı.'), 400
        try:
            parsed = urlparse(source)
            if source and (parsed.scheme not in ('http','https') or not parsed.hostname):
                return jsonify(hata='Kaynak bağlantısı http veya https olmalıdır.'), 400
        except ValueError:
            return jsonify(hata='Geçersiz kaynak bağlantısı.'), 400
        image = {'Uzay':'space.webp','Bilim':'cosmos.webp','Şifreler ve belgeler':'book.webp'}.get(info,'hero.webp')
        with connect() as conn:
            new = conn.execute('INSERT INTO icerik (baslik,aciklama,bilgi,durum,detay,kaynak,gorsel) VALUES (?,?,?,?,?,?,?)',
                               (title, desc, info, state, detail_text, source, image))
            row = conn.execute('SELECT * FROM icerik WHERE id=?',(new.lastrowid,)).fetchone()
        return jsonify(dict(row)), 201
    return app

app = create_app()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
