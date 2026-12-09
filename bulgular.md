# Bulgular
 
## Sonuç Değerlendirmesi (5 cümle)
Model: openai/gpt-oss-20b, 10 başlık, her prompt temperature 0 ve 1'de ikişer kez çalıştırıldı.
 
| Prompt | T=0 (#1, #2) | T=1 (#1, #2) | Biçim uyumu |
|---|---|---|---|
| p1_kisa | 8, 8 | 9, 8 | 10/10 |
| p2_ayrintili | 9, 9 | 9, 9 | 10/10 |
| p3_fewshot | 10, 10 | 10, 10 | 10/10 |
| p4_format | 9, 9 | 8, 9 | 10/10 |
 
1. Few-shot'lı prompt (p3) her iki sıcaklıkta ve dört çalıştırmanın hepsinde 10/10 alarak en iyi sonucu verdi; kısa prompt 8-9, ayrıntılı prompt 9, formatlı prompt 8-9 aldı.
2. Kategori tanımları (p1→p2) "yapay zeka destekli cihaz kanseri tespit ediyor" başlığını düzeltti ama "teknoloji şirketinin hisseleri düştü" başlığında model hâlâ teknoloji dedi; bu sınır vakasını ancak örnekler (p3) çözdü.
3. Çıktı formatı kuralı (p4) fayda sağlamadı, çünkü biçim uyumu kısa promptta bile zaten 10/10'du ve p4'ün doğruluğu p3'ten düşük kaldı (T=0'da 9'a karşı 10), bu fark tek bir başlıktan geldiği için büyük olasılıkla rastgele etkidir.
4. Temperature 0'da iki çalıştırma birebir aynı çıktı verirken temperature 1'de p1 (9 ve 8) ve p4 (8 ve 9) çalıştırmalar arasında değişti, yani rastgelelik doğruluğu oynatabiliyor, p3 ise iki sıcaklıkta da kararlı kaldı.
5. Hatalar yalnızca iki üç sınır vakası başlıkta toplandığı ve tek bir başlık skoru 10 puan oynattığı için p2, p4 ve p1 arasındaki küçük farklar kesin sayılmaz; yalnızca p3'ün kararlı üstünlüğü ve kısa promptun en zayıf olduğu eğilimi güvenilir görünüyor.
 
## Sohbet Soruları
1. Few-shot örnekler neden bazen sonucu iyileştirir? Model, görevin tanımını ve beklenen çıktı biçimini örneklerden çıkarır; belirsiz sınır vakalarında hangi kategoriye gidileceğini ve cevabın nasıl yazılacağını netleştirir. Görev zaten kolaysa kazanç olmaz, kötü seçilmiş örnekler ise yanlış yönlendirebilir.
2. Neden aynı anda tek değişiklik yapıyoruz? Aynı anda birden çok şey değişirse skor farkının hangi değişiklikten geldiği ayırt edilemez; tek değişiklik, neden-sonuç ilişkisini ölçülebilir kılar.
3. 10 örnek bir sonuç için yeterli mi, neden? Hayır; tek bir örnek skoru %10 oynatır, rastgelelik ve şans farkı yorum yapmayı güvenilmez kılar. 10 örnek yalnızca yön gösterir, kesin sonuç için onlarca-yüzlerce örnek ve tekrar gerekir.
 