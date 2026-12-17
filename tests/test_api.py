"""Flask test istemcisi ile kalıcılık, API ve sayfa rotaları."""
import sys,tempfile,unittest,sqlite3,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from app import create_app
class ApiTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory()
  self.db=Path(self.tmp.name)/'test.db'
  self.app=create_app({'DATABASE':str(self.db),'TESTING':True})
  self.client=self.app.test_client()
 def tearDown(self): self.tmp.cleanup()
 def test_pages(self):
  for path in ('/','/icerikler','/ekle','/hakkinda','/gizem/1'):
   res=self.client.get(path); self.assertEqual(res.status_code,200)
   for nav in ('Ana Sayfa','İçerikler','Ekle','Hakkında'): self.assertIn(nav,res.get_data(as_text=True))
 def test_initial_records(self):
  rows=self.client.get('/api/icerikler').json
  self.assertEqual(len(rows),12)
  self.assertEqual(self.client.get('/api/icerikler/1').json['baslik'],'Voynich El Yazması')
 def test_persistence(self):
  result=self.client.post('/api/icerikler',json={'baslik':'Test','aciklama':'Açıklama','bilgi':'Bilim'})
  self.assertEqual(result.status_code,201)
  self.assertEqual(len(self.client.get('/api/icerikler').json),13)
  fresh=create_app({'DATABASE':str(self.db),'TESTING':True}).test_client()
  self.assertEqual(len(fresh.get('/api/icerikler').json),13)
 def test_invalid(self):
  for data in ({},{'baslik':'  ','aciklama':'Deneme','bilgi':'Bilim'},{'baslik':'x','aciklama':'y','bilgi':'z','kaynak':'javascript:alert(1)'}):
   self.assertEqual(self.client.post('/api/icerikler',json=data).status_code,400)
  self.assertEqual(len(self.client.get('/api/icerikler').json),12)
 def test_expanded_detail_migration(self):
  old=json.loads((Path(__file__).resolve().parents[1]/'data/legacy_details.json').read_text(encoding='utf-8'))
  legacy=old['Voynich El Yazması'][1]
  with sqlite3.connect(self.db) as conn:
   conn.execute('UPDATE icerik SET detay=?,kaynak=? WHERE id=1',(legacy['detay'],legacy['kaynak']))
   conn.execute('UPDATE icerik SET detay=? WHERE id=2',('Kullanıcı tarafından düzenlenen içerik',))
   conn.execute('DELETE FROM icerik WHERE id >= 9')
  self.client.post('/api/icerikler',json={'baslik':'Kullanıcı kaydı','aciklama':'Örnek açıklama','bilgi':'Bilim','detay':'Kendi açıklamam'})
  fresh=create_app({'DATABASE':str(self.db),'TESTING':True}).test_client()
  rows=fresh.get('/api/icerikler').json
  self.assertEqual(len(rows),13)
  self.assertEqual(len(rows[0]['detay'].split('\n\n')),5)
  self.assertEqual(rows[1]['detay'],'Kullanıcı tarafından düzenlenen içerik')
  self.assertEqual(next(row['detay'] for row in rows if row['baslik']=='Kullanıcı kaydı'),'Kendi açıklamam')
 def test_not_found(self): self.assertEqual(self.client.get('/api/icerikler/999').status_code,404)
if __name__=='__main__': unittest.main(verbosity=2)
