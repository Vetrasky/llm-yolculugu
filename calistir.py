import csv, os, sys, time
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

TEMPS, RUNS = [0, 1], 2
KATS = ["spor", "ekonomi", "teknoloji", "saglik", "kultur"]
client = Groq(api_key=os.environ["GROQ_API_KEY"], max_retries=6)
mevcut = {m.id for m in client.models.list().data}
MODEL = next((m for m in ["llama-3.3-70b-versatile", "llama-3.1-8b-instant", "openai/gpt-oss-20b", "openai/gpt-oss-120b"] if m in mevcut), None)
if not MODEL:
    sys.exit(f"Uygun model yok. Erişilebilen modeller: {sorted(mevcut)}")
print("Model:", MODEL)

# Her prompt bir öncekine TEK şey ekler.
P1 = "Haber başlığının kategorisini şunlardan biri olarak yaz: spor, ekonomi, teknoloji, saglik, kultur.\nBaşlık: {b}"
P2 = P1 + ("\n\nKategori tanımları (haberin ANA konusuna göre seç):\n"
           "spor: müsabaka, sporcu, takım. ekonomi: para, faiz, kur, hisse, fiyat, piyasa. "
           "teknoloji: cihaz, yazılım, yapay zeka ürünü. saglik: hastalık, tedavi, sağlıklı yaşam. "
           "kultur: sinema, müzik, sanat, sergi, belgesel.")
ORNEK = ("\n\nÖrnekler:\n"
         "Başlık: Bankanın yapay zeka yatırımı hisselerini yükseltti -> ekonomi\n"
         "Başlık: Ünlü futbolcunun hayatı dizi oldu -> kultur\n"
         "Başlık: Akıllı bileklik uyku düzenini ölçüyor -> teknoloji\n"
         "Başlık: Hastanede robotik cerrahi dönemi başladı -> saglik\n"
         "Başlık: Basketbol finalinde uzatma heyecanı -> spor")
P3 = P2 + ORNEK
P4 = P3 + "\n\nYalnızca kategori adını, küçük harfle ve Türkçe karakter kullanmadan yaz. Başka hiçbir şey yazma."
PROMPTLAR = {"p1_kisa": P1, "p2_ayrintili": P2, "p3_fewshot": P3, "p4_format": P4}

TR = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")
def norm(s): return s.translate(TR).lower().strip()

def tahmin(p, b, temp):
    ham = client.chat.completions.create(
        model=MODEL, temperature=temp,
        messages=[{"role": "user", "content": p.format(b=b)}]
    ).choices[0].message.content or ""
    n = norm(ham)
    bulunan = [(n.find(k), k) for k in KATS if k in n]
    return (min(bulunan)[1] if bulunan else "?"), n in KATS, ham.strip()

veri = list(csv.DictReader(open("veri.csv", encoding="utf-8")))
assert all(v["dogru"] in KATS for v in veri), "veri.csv 'dogru' sütunu geçersiz"

with open("sonuclar.csv", "w", newline="", encoding="utf-8") as f, \
     open("ham_cevaplar.csv", "w", newline="", encoding="utf-8") as g:
    w, h = csv.writer(f), csv.writer(g)
    w.writerow(["model", "prompt", "temperature", "calisma", "dogru", "bicim_uyumu", "toplam"])
    h.writerow(["prompt", "temperature", "calisma", "baslik", "beklenen", "tahmin", "ham_cevap"])
    for temp in TEMPS:
        for ad, p in PROMPTLAR.items():
            for c in range(1, RUNS + 1):
                d = bu = 0
                hatalar = []
                for v in veri:
                    t, strict, ham = tahmin(p, v["baslik"], temp)
                    d += t == v["dogru"]; bu += strict
                    h.writerow([ad, temp, c, v["baslik"], v["dogru"], t, ham.replace("\n", " ")[:200]])
                    if t != v["dogru"]: hatalar.append((v["baslik"][:35], t))
                    time.sleep(2.2)
                w.writerow([MODEL, ad, temp, c, d, bu, len(veri)])
                print(f"{ad} T={temp} #{c}: doğru {d}/{len(veri)}, biçim {bu}/{len(veri)}", hatalar, flush=True)
