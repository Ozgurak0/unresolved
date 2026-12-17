# Yapay zekâ kullanım notları
Tarih: 17.12.2026 · Araç: ChatGPT
Aşağıdaki kullanıcı mesajları konuşmada gerçekten gönderilmiştir; yazımları korunmuştur. Alınan yanıtlara ilişkin kararlar geliştirme sırasında gözlenen uygulama kararlarıdır; öğrenci kendi değerlendirmesini ve kod açıklamalarını kontrol edip kendi sözleriyle tamamlamalıdır.

| Amaç | Tam prompt | Yanıt özeti | Karar ve gerekçe |
|---|---|---|---|
| Proje planı | benim final ödevim bu önce bi sağlam proje bulalım sonra bu rubriğe uygun github da oluşturayım | Proje fikirleri ve rubrik kontrolü | Plan kabul; konu henüz seçilmedi. |
| Yaratıcı konu | ya tanıtım olmak zorunda değil sence ileriye dönük böyle çok güzel olucak yaratıcı proje fikri nedir | Gerçek bir platforma dönüşebilecek fikirler | İlk öneriler beğenilmedi, yeni alternatifler arandı. |
| Görsel yaklaşım | resimli öner | Görsel konseptlerle alternatifler sunuldu | Görsel anlatım kabul edildi. |
| Web odağı | ama uygulamadan ziyade veb sitesi olucak unutma | Web sitesi odaklı içerik siteleri, Unsolved önerisi | Web sitesi formatı ve dinamik arşiv kabul edildi. |
| Konu seçimi | bu çözülmemiş gizemler bi hoşuma gitti | UNRESOLVED konsepti, kategoriler ve kaynaklı içerik | Gizem arşivi seçildi. |
| Uygulama | sana şimdi ben github hesabımı bağlayımı bana yeni depo aç ve ayarları düzenle daha sonra bu veb sitemi attığın resimlerle profesyonel şekilde ayarla | GitHub bağlantısı ve profesyonel Flask/SQLite sitesi | Uygulama geliştirildi; görsel örnekler yerine özgün temsili görseller üretildi. |

## Görsel üretim (ChatGPT ImageGen)
- Hero: Use case: stylized-concept. Website hero image for UNRESOLVED, a Turkish editorial archive of historical and scientific mysteries. Wide cinematic landscape, monumental weathered ancient stone doorway and ruins on a misty rocky plateau at dusk, immense starry night sky with faint Milky Way, a tiny warm golden shaft of light from the doorway. Photorealistic cinematic editorial photography, deep charcoal, desaturated midnight blue, muted antique gold. Strong subject on right side, left side mostly dark open negative space for overlay. No words, text, lettering, watermark or graphics. This is an invented atmospheric illustration, not a real location.
- Book: Historical-scene editorial website illustration, horizontal photograph-like composition, close-up of an open mysterious aged medieval codex with invented unreadable script and botanical drawings, museum archive table lit by a single warm amber light, worn parchment and dark background, realistic material texture, rich antique gold and charcoal. Not an exact reconstruction of the Voynich manuscript; no readable title, no watermark.
- Space: Stylized-concept, horizontal cinematic editorial web image, radio telescope dish silhouette in remote dark desert, deep blue star-filled night sky and delicate Milky Way, subtle antique gold dusk rim light, photographic realism. No text or watermark. Representative illustration for articles about astronomy, not a photograph of a specific observatory.

## Kod açıklaması için çalışma taslağı (öğrenci doğrulayacak)
Dosya: static/script.js

```js
search.addEventListener('input', render);
```
Kullanıcı arama kutusunda her değişiklik yaptığında render fonksiyonu çalışır. API tekrar çağrılmaz; önceden yüklenen liste yeniden çizilir.

```js
normalize(record.baslik).includes(normalize(query)) &&
(!category || record.bilgi === category)
```
Başlığı ve kullanıcı girişini kenar boşluklarından arındırıp Türkçe küçük harfe çevirir ve noktalı/noktasız i harflerini eşitler; başlığın aranan metni içerip içermediğini sınar. İsteğe bağlı kategoriyle de eşleşmesi gerekir. Arama açıklamada yapılmaz.

Ek görseller:
- Cosmos: Stylized-concept: horizontal photoreal-esque editorial art for dark matter scientific mystery. Deep galaxy cluster in navy-black space, intense luminous blue and white gravitational lensing arcs around distant galaxies and faint gold stars; rich dark depth, dramatic but physically illustrative and not a scientific observation. No lettering, no text, no watermark.
- Artifact: Historical-scene editorial illustration for a documentary history website, close museum-quality still life of an ancient Roman bronze dodecahedron, twelve pentagonal faces with circular holes and small knobs at each vertex, patinated green bronze on a rough dark stone table, dramatic side lighting and charcoal background. Representative reconstruction, no captions, no watermark, wide horizontal photograph-like framing.
- Karar: Kart görselleri çeşitlendirildi; kaynak fotoğrafı sanılmaması için temsili oldukları açıklandı.

## Detay sayfası geliştirme (17.12.2026, ChatGPT)
- Tam kullanıcı promptu: dosyayı incele dedğiiğinde direk kaynağı incele butonu var orada en azından gizemi anlatan özet olmalı
- Amaç: Dış kaynağa gitmeden gizemi anlamak.
- Yanıt: Sekiz başlangıç kaydına kapsamlı Türkçe özet, bilinenler ve açık sorular eklendi. Detay sayfasında özet ilk sırada, kaynak en sonda.
- Karar: Kabul; içeriği site içinde okunabilir kılmak ve doğrulanmış kaynaklara yönlendirmeyi sürdürmek için yapıldı. Önceki veritabanı kayıtları, kullanıcı tarafından eklenen veya değiştirilen içerikleri silmeden güncellenir.

## Arşiv ve keşif deneyimi genişletme (17.12.2026, ChatGPT)
- Tam kullanıcı promptu: kardeş özeti uzun ayrıntılı tut okusunlar gidip de kaynağ agit deyip yabancı dil okuyamazlar
- Tam kullanıcı promptu: ve veb sitemi daha güzel daha meraklı yap daha fazla şey ekle
- Yanıt: 12 Türkçe inceleme (264–333 kelime), 4 yeni temsili görsel, okuma süresi, kategori kartları, son eklenenler, rastgele gizem ve ilgili dosya önerileri.
- Karar: Yabancı dildeki orijinal kaynaklar yalnızca ileri okuma için tutuldu. Tarihsel/bilimsel bulgular ve henüz doğrulanmamış yorumlar ayrıldı; Bermuda Üçgeni bir efsane olarak etiketlendi. Test ve veritabanı geçişi güncellendi.
- Yeni ImageGen görselleri: Phaistos Diski, Antikythera Mekanizması, fırtınalı okyanus, küresel yıldırım. Belgesel kanıt değil, temsili görseller olarak kullanıldı.
