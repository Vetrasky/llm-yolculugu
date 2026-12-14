# Ders Notu Özetleyici

Bu araç, üniversite öğrencileri için uzun ders notlarını kısa, maddeli bir özete çevirir.

- **Girdi:** UTF-8 kodlu `.txt` dosyası (ders notu)
- **Çıktı:** Tek cümlelik ana fikir + en fazla 7 maddelik Türkçe özet (ekrana veya dosyaya)
- **Model:** Groq `openai/gpt-oss-120b` (`.env` içinde `GROQ_MODEL=...` ile değiştirilebilir)

## Nasıl kullanılır?

```bash
pip install -r requirements.txt
cp .env.example .env                 # Windows: copy .env.example .env
# .env dosyasını açıp GROQ_API_KEY=gsk_... satırına kendi anahtarınızı yazın

python arac.py ornekler/girdi_1.txt                       # özeti ekrana yazar
python arac.py ornekler/girdi_1.txt -o ozet.txt           # özeti dosyaya yazar
python arac.py ornekler/girdi_1.txt -t 0                  # temperature (0-1, varsayılan 0.3)
```

| Seçenek | Anlamı |
|---|---|
| `girdi` | Özetlenecek `.txt` dosyası |
| `-o`, `--cikti` | Çıktı dosyası (verilmezse ekrana yazar) |
| `-t`, `--temperature` | 0-1 arası, varsayılan 0.3 |
| `-m`, `--model` | Groq model adı |

Model bulunamadı hatası alırsanız, anahtarınızın erişebildiği modelleri listeleyin ve `.env` dosyasına `GROQ_MODEL=<model-adı>` ekleyin:

```bash
python -c "from dotenv import load_dotenv; load_dotenv(); from groq import Groq; print(*sorted(m.id for m in Groq().models.list().data), sep='\n')"
```

Testler (API gerekmez): `pip install -r requirements-dev.txt`, ardından `pytest test_arac.py`
Tüm örnekleri ve temperature deneyini tek komutla üretmek için: `python toplu_test.py`

## Klasör yapısı

```
arac.py              ana araç
toplu_test.py        tüm örnekleri ve temperature deneyini tek komutla üretir
test_arac.py         kenar durumu testleri (API gerekmez)
ornekler/
  girdi_*.txt        örnek ders notları (girdi_uzun.txt: parçalama yolunu dener)
  cikti_*.txt, deney.md   güncel prompt (v3) ile üretilen çıktılar
  v1/, v2/           önceki prompt sürümlerinin çıktıları (prompt iyileştirme kanıtı)
```

`v1/` ve `v2/` klasörleri araç için gerekli değildir. "Prompt iyileştirme" bölümünde anlatılan değişikliklerin öncesini ve sonrasını karşılaştırabilmek için saklanmıştır.

## Örnek çıktılar

**1) `ornekler/girdi_1.txt` (İşletim Sistemleri - Süreç Yönetimi)**

<!--ORNEK1-->
```
Ana fikir: İşletim sistemlerinde süreç yönetimi, süreç tanımı, yaşam döngüsü, zamanlayıcı algoritmaları ve bağlam değiştirme maliyetini kapsar.

- Süreç, belleğe yüklenmiş ve CPU zamanı alan aktif varlık; her birinin adres alanı, program sayacı, yazmaçları ve yığını vardır.  
- Süreç yaşam döngüsü beş durumdan oluşur: yeni, hazır, çalışıyor, bekliyor, sonlandı; hazır durumda CPU atanmasını bekler, G/Ç başlatınca beklemeye, bitince tekrar hazır kuyruğa döner.  
- CPU zamanlayıcısı (scheduler) hazır kuyruğundaki süreçlerden hangisinin çalışacağını seçer; temel algoritmalar FCFS, SJF, öncelik tabanlı zamanlama ve Round Robin'dir.  
- Round Robin’da her sürece sabit bir zaman dilimi (time quantum) verilir; zaman dilimi dolunca süreç kuyruğun sonuna eklenir; dilim çok küçükse bağlam değiştirme maliyeti artar, çok büyükse FCFS’e benzer.  
- Bağlam değiştirme (context switch), CPU bir süreçten diğerine geçerken eski sürecin durumunu PCB'ye kaydetmesi ve yenisinin durumunu yüklemesidir; bu sürede yararlı iş yapılmaz ve saf ek yüktür.
```
<!--/ORNEK1-->

**2) `ornekler/girdi_2.txt` (Veri Yapıları - Hash Tablosu)**

<!--ORNEK2-->
```
Ana fikir: Hash tablosu, anahtar‑değer çiftlerini saklayan ve ortalama O(1) sürede arama, ekleme, silme sağlayan bir veri yapısıdır.

- Anahtar, hash fonksiyonu ile tam sayıya dönüştürülür; bu sayı tablo boyutuna göre mod alınarak dizi indisi belirlenir.  
- İki anahtar aynı indekse düştüğünde çakışma (collision) oluşur; çözüm olarak zincirleme (her indis bir bağlı liste) ve açık adresleme (boş göze yerleştirme) yöntemleri vardır.  
- Açık adreslemede doğrusal yoklama (linear probing) ve ikinci dereceden yoklama (quadratic probing) kullanılabilir.  
- Doluluk oranı (load factor) = eleman sayısı / tablo boyutu; oran 0,75’i geçtiğinde tablo iki katına büyütülür ve tüm elemanlar yeniden hash'lenir (rehashing).  
- İyi bir hash fonksiyonu anahtarları tabloya düzgün dağıtmalı ve aynı anahtar için her zaman aynı sonucu üretmelidir.  
- En kötü durumda, tüm anahtarlar aynı indekse düşerse işlemler O(n) sürecektir.
```
<!--/ORNEK2-->

Beş girdinin tüm çıktıları `ornekler/cikti_1.txt` ... `cikti_5.txt` dosyalarındadır. `ornekler/girdi_uzun.txt` (6000 karakteri aşan uzun not) parçalama yolunu dener; çıktısı `cikti_uzun.txt` dosyasındadır.

## Temperature deneyi

Aynı girdi (`girdi_1.txt`) 0, 0.5 ve 1 değerleriyle hem özetleme hem yaratıcı yazım için çalıştırıldı; sonuçlar ilk prompt (v1) için `ornekler/v1/deney.md`, ikinci prompt (v2) için `ornekler/v2/deney.md`, güncel prompt (v3) için `ornekler/deney.md` içinde. Aşağıdaki tablo v1 sonuçlarına dayanır.

| temperature | Özet | Yaratıcı yazım |
|---|---|---|
| 0 | Metne en sadık; ana fikir düz bir konu cümlesi, bilgiler doğru | Tutarlı ama tahmin edilebilir (otobüs durağı metaforu), terimler doğru kullanılmış |
| 0.5 | Bilgiler yine doğru, ama maddelerin bölünüşü değişiyor (bağlam değiştirme iki maddeye bölünmüş) | Metaforlar birbirine karışıyor (tren istasyonu + sahne), "veri yolu köprüsü" gibi metinde olmayan öğeler giriyor |
| 1 | Bilgiler doğru, ama ana fikir cümlesine yorum ekliyor ("... kontrol edilen bir sistemdir") | En özgün: kendi karakteri ("Minik") ve olay örgüsü var; ama teknik doğruluk gevşek ("Round-Robin şarkıcıları") |

**Tekrarlanan deneyler (v2 ve v3):** Özetler üç temperature değerinde de aynı biçimde ve aynı bilgilerle çıktı; fark kelime seçiminde ve maddelerin bölünüşünde kaldı (temperature 1'de bir madde ikiye bölündü, bazı İngilizce karşılıklar düştü). Yaratıcı yazım ise farkı açıkça gösterdi: temperature 0'da hikâye teknik kavramlara bağlı ve tutarlı kaldı; 0.5'te şehir metaforu kuruldu ama cümle yapıları bozuldu; 1'de büyücü ve peri gibi tamamen özgün karakterler çıktı, ancak anlamsız ifadeler de girdi ("G/Ç perişi", "sahnenin sahnesi"). Yaratıcı yazım isteği aynı olduğu halde temperature 0'da iki çalıştırma farklı hikâye üretti; yani bu modelde 0 bile tam deterministik değil.

**Sonuç ve seçimim:** Özet, metne sadık kalmalı ve kendi yorumunu katmamalı; bu yüzden özet için düşük temperature uygun. Yaratıcı yazımda ise çeşitlilik istenir; bu yüzden orada 1'e yakın bir değer daha iyi çalıştı, ama çok yükselince anlamsız ifadeler de girdi. Aracım özetleme yaptığı için varsayılan değeri **0.3** seçtim: 1'deki gibi yorum katmayacak kadar düşük, ama 0'daki gibi her seferinde birebir aynı kalıpta çıktı vermeyecek kadar esnek. Deneyde 0 ile 0.5 arasındaki özet kalitesi birbirine çok yakındı, bu yüzden aradaki 0.3 güvenli bir orta nokta oldu.

## Prompt iyileştirme

**1. tur (v1 → v2).** Çıktılar `ornekler/v1/` içinde:

| Gözlem (v1) | Değişiklik (v2) |
|---|---|
| Ana fikir bazen etiketsiz düz cümle, bazen boşluk satırı yok (`cikti_5`); biçim tutarsız | Sabit biçim: `Ana fikir: ...`, boş satır, `- ` maddeleri |
| `cikti_4`'te ekmek ve ilaç örneği, yedi madde sınırı yüzünden düştü | Örnekleri atlama; sınır yetmezse bilgileri tek maddede birleştir |
| temperature 1'de ana fikir cümlesine yorum girdi | "Yorum veya çıkarım ekleme" kuralı |

**2. tur (v2 → v3).** v2 çıktıları `ornekler/v2/` içinde. v2 ile `cikti_4` düzeldi (ekmek ve ilaç örneği geri geldi), ama yeni sorunlar çıktı:

| Gözlem (v2) | Değişiklik (v3) |
|---|---|
| `cikti_uzun`'da maddeler noktalı virgülle zincirlenmiş 80-90 kelimelik bloklara dönüşmüş (birleştirme kuralının yan etkisi) | Her madde en fazla 45 kelime |
| `cikti_1`'de "G/Ç" metne aykırı olarak "I/O" yapılmış | Terimleri ve kısaltmaları aynen koru, İngilizce karşılık ekleme |
| `cikti_5`'te ATP bilgisi iki maddede tekrar edilmiş | Aynı bilgiyi iki maddede tekrarlama |
| Yazım hataları ("seçir", "fermanti", "iç zarada") | "Yazım ve ek hatası yapma" kuralı |

## Sınırlamalar

- Yalnızca düz metin (`.txt`) okur; PDF veya Word dosyaları önce metne çevrilmelidir.
- Özet kalitesi modele bağlıdır; model metinde olmayan bilgi eklemeye karşı promptla uyarılır ama bu garanti değildir, önemli notları kaynakla karşılaştırın.
- Uzun metinlerde yüksek oranda sıkıştırma küçük yanlışlara yol açabilir: `cikti_uzun.txt`'te "Belady anomalisi" bir sayfa değiştirme algoritması gibi listelenmiş (aslında FIFO'nun bir davranışı). Uzun notların özetini kaynakla karşılaştırın.
- Parçalı özetlemede parçalar arasındaki bağlantılar kaybolabilir; bu yüzden birleştirme adımı ayrı bir promptla çalışır.

## Ne öğrendim?

1. `argparse` ile bir Python programını terminalden dosya adı ve seçeneklerle çalışan gerçek bir araca çevirmeyi öğrendim.
2. Türkçe karakterlerin bozulmaması için dosyaları `encoding="utf-8"` ile okuyup yazmam gerektiğini, Windows'ta çıktıyı dosyaya yönlendirirken de bunun önemli olduğunu öğrendim.
3. Temperature yükseldikçe çıktının daha çeşitli ama daha az tutarlı olduğunu, bu yüzden özet için düşük, yaratıcı yazım için yüksek değer seçmem gerektiğini deneyerek gördüm.
4. Prompt'ta bir kuralı düzeltmenin başka bir sorun çıkarabildiğini öğrendim: örneğin bilgileri tek maddede birleştirme kuralı, maddeleri fazla uzatınca ikinci turda kelime sınırı eklemem gerekti.
5. Uzun metni parçalara bölüp ayrı ayrı özetlemeyi, boş dosya ve bozuk kodlama gibi kenar durumlarını düşünmenin küçük bir betiği gerçek bir araca dönüştürdüğünü öğrendim.