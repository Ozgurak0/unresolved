# Test Notları
17.12.2026 — Chromium (Playwright), Flask ve geçici SQLite veritabanı. Başlangıçta 12 kayıt. T7 testi yalnızca geçici veritabanında ek kayıt oluşturur.

| No | Girdi | Beklenen sonuç | Gerçekleşen sonuç | Karar | Ekran görüntüsü |
|---|---|---|---|---|---|
| T1 | Voynich | 1 kart ve sayaç 1 | Voynich El Yazması, 1 gizem bulundu | Geçti | 02-arama.png |
| T2 |   vOYNICh   | Aynı kart | 1 kart | Geçti | — |
| T3 | zzzzzzz | 0 kart, boş mesaj | 0 gizem bulundu, Sonuç bulunamadı | Geçti | 03-bos-sonuc.png |
| T4 | Temizle ve üç boşluk | 12 kart; API bir kez | 12 kart, 1 API çağrısı | Geçti | — |
| T5 | Dört sayfada dört menü bağlantısı | 16 bağlantı doğru | 16/16 doğru | Geçti | — |
| T6 | 390 px, Tab | Dört sayfada taşma yok; arama ve temizle odaklanabilir | Taşma yok, search ve clear odaklandı | Geçti | 05-mobil.png |
| T7 | Derin Deniz Test Kaydı | Yenilemeden sonra 13 kayıt | Yeni kart bulunuyor | Geçti | 04a-ekle-formu.png, 04b-kaydedilen-kart.png |
| T8 | Sunucu durduruldu ve yeni sunucu açıldı | 13 kayıt korunur | 13 kayıt SQLite üzerinden geldi | Geçti | — |
| T9 | Boş başlık (UI ve API) | Hata; API 400; kayıt artmaz | Hata gösterildi, API 400, kayıt sayısı 13 | Geçti | — |
| T10 | 12 gizem detayı, 390 px mobil | Her gizemde özet, dört açıklama ve en altta kaynak; mobil taşma yok | 12/12 detay ve mobil kontrol başarılı | Geçti | 06-gizem-detayi.png |
| T11 | Kategori bağlantısı, rastgele gizem ve öneriler | Başlık filtresi, rastgele detay ve üç öneri | Kategori filtresi, rastgele seçim ve öneriler çalıştı | Geçti | — |

Ana sayfa ekran görüntüsü: screenshots/01-ana-sayfa.png.
Test ortamında öğrenci verileri değiştirilmemiştir.
