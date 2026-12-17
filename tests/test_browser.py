"""Gerçek Chromium tarayıcı ve geçici SQLite ile T1–T9."""
import os, sys, tempfile, threading
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from app import create_app
from werkzeug.serving import make_server
from playwright.sync_api import sync_playwright, expect

ROOT=Path(__file__).resolve().parents[1]
SHOTS=ROOT/'screenshots'
SHOTS.mkdir(exist_ok=True)
results=[]
def passed(n, input_text, expected, actual, screenshot='—'):
    results.append((n,input_text,expected,actual,'Geçti',screenshot))
def serve(db):
    app=create_app({'DATABASE':str(db),'TESTING':True})
    server=make_server('127.0.0.1',0,app,threaded=True)
    thread=threading.Thread(target=server.serve_forever,daemon=True)
    thread.start()
    return app,server,thread,f'http://127.0.0.1:{server.server_port}'
def snap(page,name):
    page.screenshot(path=str(SHOTS/name),full_page=True)
with tempfile.TemporaryDirectory() as temp, sync_playwright() as pw:
    db=Path(temp)/'site.db'
    app,server,thread,url=serve(db)
    exe=os.environ.get('CHROMIUM_PATH')
    browser=pw.chromium.launch(executable_path=exe or None,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1440,'height':1000},device_scale_factor=1)
    page.goto(url); expect(page.locator('#total-count')).to_have_text('8')
    snap(page,'01-ana-sayfa.png')
    calls=[]
    page.on('request',lambda req:calls.append(req.url) if req.url.endswith('/api/icerikler') else None)
    page.goto(url+'/icerikler'); expect(page.locator('.card')).to_have_count(8)
    search=page.locator('#search')
    search.fill('Voynich'); expect(page.locator('.card')).to_have_count(1); expect(page.locator('#result-count')).to_have_text('1 gizem bulundu')
    snap(page,'02-arama.png')
    passed('T1','Voynich','1 kart ve sayaç 1','Voynich El Yazması, 1 gizem bulundu','02-arama.png')
    search.fill('  vOYNICh  '); expect(page.locator('.card')).to_have_count(1)
    passed('T2','  vOYNICh  ','Aynı kart','1 kart')
    search.fill('zzzzzzz'); expect(page.locator('.card')).to_have_count(0); expect(page.locator('#empty')).to_be_visible(); expect(page.locator('#result-count')).to_have_text('0 gizem bulundu')
    snap(page,'03-bos-sonuc.png')
    passed('T3','zzzzzzz','0 kart, boş mesaj','0 gizem bulundu, Sonuç bulunamadı','03-bos-sonuc.png')
    page.locator('#clear').click(); expect(page.locator('.card')).to_have_count(8); expect(search).to_have_value('')
    search.fill('   '); expect(page.locator('.card')).to_have_count(8)
    assert len(calls)==1, calls
    passed('T4','Temizle ve üç boşluk','8 kart; API bir kez','8 kart, 1 API çağrısı')
    routes={'Ana Sayfa':'/','İçerikler':'/icerikler','Ekle':'/ekle','Hakkında':'/hakkinda'}
    for route in routes.values():
        for label,dest in routes.items():
            page.goto(url+route)
            page.get_by_role('navigation').get_by_role('link',name=label,exact=True).click()
            assert page.url==url+dest
    passed('T5','Dört sayfada dört menü bağlantısı','16 bağlantı doğru','16/16 doğru')
    page.goto(url+'/icerikler'); page.set_viewport_size({'width':390,'height':844}); expect(page.locator('.card')).to_have_count(8)
    for route in routes.values():
        page.goto(url+route)
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),route
    page.goto(url+'/icerikler'); expect(page.locator('.card')).to_have_count(8)
    seen=set()
    for _ in range(18):
        page.keyboard.press('Tab'); seen.add(page.evaluate('document.activeElement.id'))
    assert {'search','clear'} <= seen,seen
    page.locator('#search').focus(); snap(page,'05-mobil.png')
    passed('T6','390 px, Tab','Dört sayfada taşma yok; arama ve temizle odaklanabilir','Taşma yok, search ve clear odaklandı','05-mobil.png')
    page.set_viewport_size({'width':1440,'height':1000})
    page.goto(url+'/ekle'); page.locator('#baslik').fill('Derin Deniz Test Kaydı'); page.locator('#aciklama').fill('Bu kayıt ekleme testini doğrulamak için oluşturuldu.')
    page.locator('#bilgi').select_option('Doğa'); page.locator('#detay').fill('Yalnızca geçici test veritabanında tutulur.')
    snap(page,'04a-ekle-formu.png')
    page.get_by_role('button',name='Gizemi kaydet').click(); expect(page.locator('#form-message')).to_have_text('Gizem başarıyla kaydedildi.')
    page.goto(url+'/icerikler'); expect(page.locator('.card')).to_have_count(9)
    page.reload(); expect(page.locator('.card')).to_have_count(9); page.locator('#search').fill('Derin Deniz Test Kaydı'); expect(page.locator('.card')).to_have_count(1)
    snap(page,'04b-kaydedilen-kart.png')
    passed('T7','Derin Deniz Test Kaydı','Yenilemeden sonra 9 kayıt','Yeni kart bulunuyor','04a-ekle-formu.png, 04b-kaydedilen-kart.png')
    server.shutdown(); thread.join(); server.server_close()
    app,server,thread,url=serve(db)
    page.goto(url+'/icerikler'); expect(page.locator('.card')).to_have_count(9)
    passed('T8','Sunucu durduruldu ve yeni sunucu açıldı','9 kayıt korunur','9 kayıt SQLite üzerinden geldi')
    page.goto(url+'/ekle'); page.locator('#aciklama').fill('Boş başlık testi'); page.locator('#bilgi').select_option('Bilim'); page.get_by_role('button',name='Gizemi kaydet').click()
    expect(page.locator('#form-message')).to_have_text('Başlık boş bırakılamaz.')
    client=app.test_client(); assert client.post('/api/icerikler',json={'baslik':'   ','aciklama':'Test','bilgi':'Bilim'}).status_code==400
    assert len(client.get('/api/icerikler').json)==9
    passed('T9','Boş başlık (UI ve API)','Hata; API 400; kayıt artmaz','Hata gösterildi, API 400, kayıt sayısı 9')
    page.goto(url+'/icerikler')
    expect(page.locator('.card')).to_have_count(9)
    page.get_by_role('link',name='Voynich El Yazması dosyasını incele').click()
    expect(page.get_by_role('heading',name='Gizemin özeti')).to_be_visible()
    expect(page.get_by_role('heading',name='Bilinenler ve araştırmalar')).to_be_visible()
    expect(page.get_by_role('heading',name='Cevapsız sorular ve olasılıklar')).to_be_visible()
    expect(page.get_by_role('link',name='Kaynağı incele')).to_be_visible()
    assert len(page.locator('.detail-summary .detail-text').inner_text()) > 200
    snap(page,'06-gizem-detayi.png')
    for record in range(1,9):
        page.goto(url+'/gizem/'+str(record))
        expect(page.locator('.detail-summary .detail-text')).to_be_visible()
        expect(page.locator('.detail-article .detail-text')).to_have_count(2)
    page.set_viewport_size({'width':390,'height':844})
    page.goto(url+'/gizem/1')
    expect(page.locator('.detail-summary .detail-text')).to_be_visible()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    passed('Ek test', '8 gizem detayı, 390 px mobil', 'Her gizemde özet, iki açıklama ve en altta kaynak; mobil taşma yok', '8/8 detay ve mobil kontrol başarılı', '06-gizem-detayi.png')
    browser.close(); server.shutdown(); thread.join(); server.server_close()
notes=['# Test Notları','17.12.2026 — Chromium (Playwright), Flask ve geçici SQLite veritabanı. Başlangıçta 8 kayıt. T7 testi yalnızca geçici veritabanında ek kayıt oluşturur.','', '| No | Girdi | Beklenen sonuç | Gerçekleşen sonuç | Karar | Ekran görüntüsü |','|---|---|---|---|---|---|']
notes+=['| '+' | '.join(row)+' |' for row in results]
notes+=['','Ana sayfa ekran görüntüsü: screenshots/01-ana-sayfa.png.','Test ortamında öğrenci verileri değiştirilmemiştir.']
(ROOT/'TEST_NOTLARI.md').write_text('\n'.join(notes)+'\n',encoding='utf-8')
print('T1–T9: 9/9 geçti; ek gizem detayı testi geçti')
