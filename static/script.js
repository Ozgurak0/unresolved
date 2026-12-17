'use strict';
const $ = (selector) => document.querySelector(selector);
const api = '/api/icerikler';
const images = new Set(['hero.webp','book.webp','space.webp','cosmos.webp','artifact.webp','phaistos.webp','mechanism.webp','ocean.webp','lightning.webp']);
const imagePath = name => '/static/images/' + (images.has(name) ? name : 'hero.webp');
const node = (tag, cls, text) => {
  const el = document.createElement(tag);
  if (cls) el.className = cls;
  if (text !== undefined) el.textContent = text;
  return el;
};
async function fetchJSON(url, options) {
  const response = await fetch(url, options);
  const result = await response.json();
  if (!response.ok) throw new Error(result.hata || 'İstek tamamlanamadı.');
  return result;
}
function readTime(record) { return Math.max(1, Math.ceil((record.detay || record.aciklama || "").trim().split(/\s+/).length / 150)); }
function createCard(record) {
  const article = node('article', 'card');
  const media = node('a', 'card-image');
  media.href = '/gizem/' + record.id;
  media.setAttribute('aria-label', record.baslik + ' detayları');
  const img = node('img');
  img.src = imagePath(record.gorsel); img.alt = ''; img.loading = 'lazy';
  media.append(img);
  const status = node('span', 'status', record.durum);
  media.append(status);
  const body = node('div','card-body');
  const label = node('div','card-meta'); label.append(node('span','category',record.bilgi),node('span','read-time',readTime(record)+' dk okuma'));
  body.append(label, node('h3','',record.baslik), node('p','',record.aciklama));
  const link = node('a','text-link','Dosyayı incele ›'); link.href = media.href;
  link.setAttribute('aria-label', record.baslik + ' dosyasını incele'); body.append(link);
  article.append(media,body);
  return article;
}
const normalize = text => text.trim().toLocaleLowerCase('tr-TR').replace(/ı/g, 'i');
function filterRecords(records, query, category) {
  // Arama sadece başlıkta yapılır; kategori ayrıca filtrelenir.
  return records.filter(record => normalize(record.baslik).includes(normalize(query)) &&
    (!category || record.bilgi === category));
}
async function loadHome() {
  try {
    const list = await fetchJSON(api);
    $('#total-count').textContent = list.length;
    $('#category-count').textContent = new Set(list.map(x=>x.bilgi)).size;
    $('#featured-grid').replaceChildren(...list.slice(0,3).map(createCard));
    $('#home-status').hidden = true;
    $('#new-grid').replaceChildren(...list.slice(-3).reverse().map(createCard));
    const categories = [...new Set(list.map(x=>x.bilgi))].sort((a,b)=>a.localeCompare(b,'tr'));
    const descriptions = {'Bilim':'Evrenin ve fiziğin açık soruları', 'Tarih ve arkeoloji':'Geçmişten kalan bilinmeyenler', 'Doğa':'Dünyanın sıra dışı olayları', 'Şifreler ve belgeler':'Okunamayan yazılar ve eski belgeler', 'Uzay':'Kozmosun cevapsız soruları'};
    $('#category-grid').replaceChildren(...categories.map(name=>{
      const link=node('a','category-tile'); link.href='/icerikler?kategori='+encodeURIComponent(name);
      link.append(node('span','category-count',list.filter(x=>x.bilgi===name).length+' dosya'),node('h3','',name),node('p','',descriptions[name] || 'Bu kategorideki gizemleri keşfet'),node('span','text-link','Keşfet ›'));
      return link;
    }));
    if(list.length) $('#random-mystery').addEventListener('click',event=>{
      event.preventDefault(); window.location.href='/gizem/'+list[Math.floor(Math.random()*list.length)].id;
    });
  } catch(error) { $('#home-status').textContent = 'Arşiv yüklenemedi: ' + error.message; }
}
async function loadArchive() {
  const search = $('#search'), category = $('#category'), clear = $('#clear');
  try {
    // API yalnızca bir kez çağrılır; yazarken tarayıcıdaki liste kullanılır.
    const records = await fetchJSON(api);
    for (const item of [...new Set(records.map(x=>x.bilgi))].sort((a,b)=>a.localeCompare(b,'tr'))) {
      const option = node('option','',item); option.value = item; category.append(option);
    }
    function render() {
      const filtered = filterRecords(records,search.value,category.value);
      $('#archive-grid').replaceChildren(...filtered.map(createCard));
      $('#result-count').textContent = filtered.length + ' gizem bulundu';
      $('#empty').hidden = filtered.length !== 0;
    }
    search.addEventListener('input', render);
    category.addEventListener('change', render);
    clear.addEventListener('click', () => {search.value=''; category.value=''; render(); search.focus();});
    const selected = new URLSearchParams(location.search).get('kategori');
    if (selected && [...category.options].some(o=>o.value===selected)) category.value=selected;
    render();
  } catch(error) {
    $('#result-count').textContent = 'Arşiv yüklenemedi';
    $('#archive-error').hidden = false; $('#archive-error').textContent = error.message;
  }
}
function setupForm() {
  const form = $('#add-form'), message = $('#form-message'), saved = $('#saved-link');
  form.addEventListener('submit', async event => {
    event.preventDefault();
    const payload = Object.fromEntries(new FormData(form));
    saved.hidden = true;
    message.className = '';
    if (!payload.baslik.trim()) {
      message.textContent='Başlık boş bırakılamaz.'; message.className='error'; $('#baslik').focus(); return;
    }
    if (!payload.aciklama.trim() || !payload.bilgi) {
      message.textContent='Açıklama ve kategori zorunludur.'; message.className='error'; return;
    }
    const button = form.querySelector('button'); button.disabled = true;
    try {
      const item = await fetchJSON(api,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)});
      message.textContent='Gizem başarıyla kaydedildi.'; message.className='success';
      saved.href='/gizem/'+item.id; saved.hidden=false; form.reset();
    } catch(error) { message.textContent=error.message; message.className='error'; }
    finally { button.disabled=false; }
  });
}
async function loadDetail() {
  const target = $('#detail-content');
  try {
    const record = await fetchJSON(api+'/'+$('.detail-page').dataset.record);
    const img = node('img','detail-image'); img.src=imagePath(record.gorsel); img.alt='Temsili gizem görseli';
    const meta = node('div','detail-meta'); meta.append(node('span','category',record.bilgi),node('span','status static',record.durum),node('span','read-time',readTime(record)+' dk okuma'));
    const source = node('div','source-box');
    if (record.kaynak && /^https?:\/\//i.test(record.kaynak)) {
      const a=node('a','text-link','Kaynağı incele ›'); a.href=record.kaynak; a.target='_blank'; a.rel='noopener noreferrer'; source.append(a);
    } else {source.append(node('p','','Bu kayıt için henüz kaynak eklenmedi.'));}
    const paragraphs = (record.detay || '').split(/\n\s*\n/).map(text => text.trim()).filter(Boolean);
    const overview = node('section','detail-summary');
    overview.append(node('h2','','Gizemin özeti'), node('p','detail-text',paragraphs[0] || record.aciklama));
    const figure = node('figure','detail-figure');
    figure.append(img,node('figcaption','image-note','Temsili görsel · Yapay zekâ ile üretildi'));
    const summary = node('div','detail-summary-grid');
    summary.append(overview,figure);
    const article = node('article','detail-article');
    if (paragraphs.length > 1) {
      const headings = paragraphs.length === 5 ? ['Gizemin ortaya çıkışı','Bilinenler ve araştırmalar','Olası açıklamalar','Cevapsız sorular ve olasılıklar'] : ['Bilinenler ve araştırmalar','Cevapsız sorular ve olasılıklar'];
      paragraphs.slice(1).forEach((text,i)=>{
        if(headings[i]) article.append(node('h2','',headings[i]));
        article.append(node('p','detail-text',text));
      });
    }
    const reference = node('section','detail-reference');
    reference.append(node('h2','','Kaynak ve ileri okuma'),node('p','source-note','Türkçe inceleme yukarıda yer alır. Orijinal kaynak, doğrulama ve daha ileri araştırma için isteğe bağlıdır.'),source);
    target.replaceChildren(meta,node('h1','',record.baslik),node('p','intro',record.aciklama),summary,article,reference);
    document.title=record.baslik+' | UNRESOLVED';
    try {
      const list=await fetchJSON(api);
      const others=list.filter(x=>x.id!==record.id);
      const related=[...others.filter(x=>x.bilgi===record.bilgi),...others.filter(x=>x.bilgi!==record.bilgi)].slice(0,3);
      if(related.length){
        const section=node('section','related-section'), grid=node('div','cards');
        section.append(node('h2','','Merakınız burada bitmesin'),node('p','related-intro','Sıradaki gizem dosyanızı keşfedin.'),grid);
        grid.replaceChildren(...related.map(createCard)); target.append(section);
      }
    } catch (_) { /* Ana dosya, öneriler yüklenemese de okunabilir. */ }
  } catch(error) {target.textContent=error.message;}
}
if ($('#featured-grid')) loadHome();
if ($('#archive-grid')) loadArchive();
if ($('#add-form')) setupForm();
if ($('#detail-content')) loadDetail();
