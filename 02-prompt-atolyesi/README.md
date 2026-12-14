# 02 - Prompt Mühendisliği Atölyesi

**Görev:** Haber başlığını 5 kategoriden birine ayırma (spor, ekonomi, teknoloji, saglik, kultur), 10 örnek.
**Etiket kuralı:** Doğru cevap, haberin ANA konusudur. Sınır vakaları kasıtlı (ör. teknoloji şirketinin hisse düşüşü = ekonomi).
**Ölçüm:** `dogru` (kategori doğru mu) ve `bicim_uyumu` (cevap yalnızca kategori adı mı) ayrı sayılır.
**Rastgelelik:** Her prompt temperature 0 ve 1'de ikişer kez çalışır.

## Promptlar (her biri öncekine tek şey ekler)
| Prompt | Eklenen tek değişiklik |
|---|---|
| p1_kisa | Başlangıç: kategori listesi + başlık |
| p2_ayrintili | + kategori tanımları |
| p3_fewshot | + 5 örnek (test setiyle çakışmaz) |
| p4_format | + "yalnızca kategori adı" çıktı kuralı |

## Çalıştırma
```
pip install -r requirements.txt
# .env.example dosyasını .env yap, anahtarını yaz
python calistir.py
```
Çıktı: `sonuclar.csv`, `ham_cevaplar.csv`. Süre ~6 dk (rate limit için bekleme var).

## Dosyalar
`veri.csv` (elle hazırlanan doğru cevaplar), `calistir.py`, `sonuclar.csv`, `ham_cevaplar.csv`, `bulgular.md`

## Prompt Günlüğü (ölçülen sonuçlar, model: openai/gpt-oss-20b)
| Prompt | Değişiklik | T=0 (#1, #2) | T=1 (#1, #2) |
|---|---|---|---|
| p1_kisa | başlangıç | 8, 8 | 9, 8 |
| p2_ayrintili | +kategori tanımları | 9, 9 | 9, 9 |
| p3_fewshot | +5 örnek | 10, 10 | 10, 10 |
| p4_format | +yalnızca kategori adı kuralı | 9, 9 | 8, 9 |

Sonuç: en iyi ve en kararlı prompt p3_fewshot. Ayrıntılı yorum `bulgular.md` dosyasında.