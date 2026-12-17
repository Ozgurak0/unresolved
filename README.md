# UNRESOLVED — Gizem Arşivi

Tarihin ve bilimin henüz yanıtlanmamış sorularına merak duyan öğrenciler ve okuyucular için kaynaklı, dinamik bir web sitesi. BPR201 İnternet Tabanlı Programlama final projesi.

GitHub: https://github.com/Ozgurak0/unresolved

## Kurulum
Python 3.10+ kullanın.

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python seed.py
python app.py
```
Tarayıcıda http://localhost:5000 adresini açın. Codespaces'te 5000 numaralı portu açın. GitHub Pages statik olduğu için Flask/SQLite sunucusunu tek başına çalıştıramaz.

SQLite dosyası repoya eklenmez. `seed.py` ilk kurulumda `data/site.db` oluşturur, `data/seed.json` içindeki 12 başlangıç kaydını ekler; eski sürümlerde eksik örnekleri tamamlar ve kullanıcı kayıtlarını silmez. Uygulama başlarken de otomatik hazırlanır.

## Mimari
- `app.py`: Flask sayfa rotaları ve JSON API; parametrik SQL sorguları.
- `schema.sql`: icerik tablosunun şeması.
- `seed.py`, `data/seed.json`: ilk kurulum.
- `templates/`: ortak menü, ana sayfa, arşiv, ekle, hakkında, detay.
- `static/style.css`, `static/script.js`, `static/images/`: arayüz, API iletişimi ve görseller.
- `screenshots/`: test ekran görüntüleri.
- `tests/test_browser.py`: tarayıcı ve API testleri.

### Şema
| Alan | Tip | Açıklama |
|---|---|---|
| id | INTEGER | Otomatik birincil anahtar |
| baslik | TEXT | Zorunlu, boş olamaz |
| aciklama | TEXT | Zorunlu |
| bilgi | TEXT | Kategori |
| durum | TEXT | Gizemin çözülme durumu |
| detay | TEXT | Bilinenler ve açık sorular |
| kaynak | TEXT | HTTP/HTTPS bağlantısı |
| gorsel | TEXT | Yerel temsili görsel adı |
| olusturma | TEXT | Otomatik tarih |

### API
- GET /api/icerikler — tüm kayıtlar (JSON, 200)
- GET /api/icerikler/<id> — tek kayıt (200 veya 404)
- POST /api/icerikler — JSON kayıt ekler (201; eksik/geçersiz alan 400).
Örnek: `{"baslik":"Örnek gizem","aciklama":"Örnek açıklama","bilgi":"Bilim"}`. Diğer alanlar isteğe bağlıdır.
Arama sayfası tüm kayıtları açılışta bir kez GET ile alır, yazarken sadece başlıkta Türkçe küçük harf dönüşümü, noktalı/noktasız i eşitlemesi ve trim ile filtreler. Kategori seçeneği ayrı bir ek filtredir.

## Test
`pip install playwright pillow`, ardından `playwright install chromium` ve `python tests/test_browser.py`. Yerel Chromium varsa `CHROMIUM_PATH` ortam değişkeni verilebilir. Testler geçici bir SQLite veritabanı kullanır; gerçek verileri değiştirmez.

## Kaynaklar ve görseller
Her başlangıç kaydı kendi kaynak bağlantısını taşır. Yale Beinecke Library, NASA Science, SETI Institute, English Heritage, Sapienza Üniversitesi kurumsal arşivi ve Induscript araştırma sayfası, NOAA, Heraklion Arkeoloji Müzesi, UCL ve bilimsel dergiler incelenmiştir. Metinler Türkçe özgün özetlerdir. Görseller ChatGPT ImageGen ile oluşturulmuş temsili görsellerdir; belgesel fotoğraf veya kanıt değildir. Formla eklenen içerikler bağımsız doğrulama gerektirir.

## Sınırlamalar
Öğrenci projesi olarak giriş/üyelik ve moderasyon içermez; internete açık gerçek bir hizmete dönüştürmeden önce yetkilendirme, spam koruması, kaynak editörlüğü ve dağıtım güvenliği eklenmelidir. Flask geliştirme sunucusu üretim amaçlı değildir.

### Gizem detayları
Her başlangıç kaydı 264–333 kelimelik, beş paragraflı Türkçe inceleme; olayın ortaya çıkışı, araştırmalar, olası açıklamalar ve açık sorular içerir. Ana sayfada kategori kartları, rastgele gizem ve son eklenenler bulunur. Detaylarda tahmini okuma süresi ve üç ilgili gizem önerilir. Kaynak bağlantısı açıklamalardan sonra yer alır. Özetler SQLite'tan API ile yüklenir. Eski başlangıç kayıtları ilk açılışta `data/legacy_details.json` ile güvenli biçimde güncellenir; kullanıcı eklemeleri ve değiştirilmiş metinler korunur. Rongorongo için kaynak: https://www.nature.com/articles/s41598-024-53063-7
