# Bulgular

## Sonuç Değerlendirmesi (5 cümle)
Model: openai/gpt-oss-20b, 10 başlık, her prompt temperature 0 ve 1'de ikişer kez çalıştırıldı.

| Prompt | T=0 (#1, #2) | T=1 (#1, #2) | Biçim uyumu |
|---|---|---|---|
| p1_kisa | 8, 8 | 9, 8 | 10/10 |
| p2_ayrintili | 9, 9 | 9, 9 | 10/10 |
| p3_fewshot | 10, 10 | 10, 10 | 10/10 |
| p4_format | 9, 9 | 8, 9 | 10/10 |

1. Dört promptu 10 haber başlığında denedim; few-shot örnekli prompt (p3) her çalıştırmada 10/10 alarak en iyi ve en kararlı sonucu verdi, kısa prompt (p1) ise 8-9 ile en zayıfı oldu.
2. Kategori tanımları eklemek (p2) "teknoloji şirketinin hisseleri düştü" başlığını düzeltti ama sıcaklık 1'de "yapay zeka destekli cihaz kanseri tespit ediyor" başlığında model yine teknoloji dedi; sınır vakalarını örnekler (p3) çözdü.
3. Çıktı formatı kuralı (p4) işe yaramadı: biçim uyumu zaten her promptta 10/10'du ve p4, p3'e bu kural eklendiği için 10'dan 9'a düştü; sıcaklık 0'da iki çalıştırma da aynı çıktığı için bu düşüş rastgelelik değil, eklenen kuralın modeli kanser başlığında yanıltmasıdır.
4. Sıcaklık 0'da aynı prompt iki kez birebir aynı sonucu verdi, sıcaklık 1'de ise p1 (9 ve 8) ile p4 (8 ve 9) çalıştırmalar arasında değişti; yani rastgelelik sonucu oynatabiliyor ve p3 iki sıcaklıkta da değişmedi.
5. Sonuçlar yalnızca 10 örneğe dayanıyor ve tek bir başlık skoru 10 puan oynatıyor; ayrıca p3'teki örnekler (banka-yapay zeka hissesi, robotik cerrahi) test başlıklarına benzediği için p3'ün 10/10'u kısmen bundan da gelmiş olabilir, bu yüzden daha çok ve farklı örnekle tekrar denemek gerekir.

## Sohbet Soruları
1. Few-shot örnekler neden bazen sonucu iyileştirir? Model, görevin tanımını ve beklenen çıktı biçimini örneklerden çıkarır; belirsiz sınır vakalarında hangi kategoriye gidileceğini ve cevabın nasıl yazılacağını netleştirir. Görev zaten kolaysa kazanç olmaz, kötü seçilmiş örnekler ise yanlış yönlendirebilir.
2. Neden aynı anda tek değişiklik yapıyoruz? Aynı anda birden çok şey değişirse skor farkının hangi değişiklikten geldiği ayırt edilemez; tek değişiklik, neden-sonuç ilişkisini ölçülebilir kılar.
3. 10 örnek bir sonuç için yeterli mi, neden? Hayır; tek bir örnek skoru %10 oynatır, rastgelelik ve şans farkı yorum yapmayı güvenilmez kılar. 10 örnek yalnızca yön gösterir, kesin sonuç için onlarca-yüzlerce örnek ve tekrar gerekir.
