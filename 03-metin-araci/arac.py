"""Ders notu özetleyici: Üniversite öğrencisi için uzun ders notunu kısa, maddeli bir özete çevirir."""
import argparse
import os
import sys

import groq
from dotenv import load_dotenv
from groq import Groq

load_dotenv()  # GROQ_API_KEY'i .env dosyasından okur

MODEL = os.environ.get("GROQ_MODEL", "openai/gpt-oss-120b")  # .env ile değiştirilebilir
PARCA_BOYUTU = 6000  # karakter; bundan uzun metinler parçalanır

SISTEM_PROMPTU = (
    "Sen bir ders notu özetleme asistanısın. Kurallar:\n"
    "- Yalnızca verilen metindeki bilgiyi kullan; yeni bilgi, yorum veya çıkarım ekleme.\n"
    "- Çıktıyı Türkçe yaz; terimleri ve kısaltmaları metindeki yazımıyla aynen koru "
    "(İngilizce karşılık ekleme, kısaltmaları değiştirme). Yazım ve ek hatası yapma.\n"
    "- Biçim: ilk satır 'Ana fikir: ' ile başlayan tek cümle; sonra boş satır; sonra '- ' ile "
    "başlayan en fazla 7 madde. Başlık, kalın yazı veya numara kullanma.\n"
    "- Her madde en fazla 45 kelime olsun; aynı bilgiyi iki maddede tekrarlama.\n"
    "- Tanımları, formülleri, sayıları, tarihleri ve metindeki örnekleri atlama; "
    "madde sınırı yetmezse birbirine yakın bilgileri aynı maddede birleştir.\n"
    "- Giriş veya kapanış cümlesi yazma."
)
BIRLESTIRME_PROMPTU = SISTEM_PROMPTU + (
    "\n- Girdi, aynı notun parça parça çıkarılmış özetleridir. Tekrarları birleştir, "
    "tüm notu kapsayan tek bir 'Ana fikir:' cümlesi ve tek bir madde listesi yaz."
)


def oku(yol):
    with open(yol, encoding="utf-8") as f:
        return f.read().strip()


def yaz(yol, metin):
    with open(yol, "w", encoding="utf-8") as f:
        f.write(metin + "\n")


def parcala(metin, boyut=PARCA_BOYUTU):
    """Metni paragraf sınırlarından, boyut'u aşmayacak parçalara böler."""
    parcalar, mevcut = [], ""
    for paragraf in metin.split("\n\n"):
        while len(paragraf) > boyut:  # tek paragraf bile çok uzunsa zorla kes
            if mevcut:
                parcalar.append(mevcut)
                mevcut = ""
            parcalar.append(paragraf[:boyut])
            paragraf = paragraf[boyut:]
        if len(mevcut) + len(paragraf) + 2 > boyut and mevcut:
            parcalar.append(mevcut)
            mevcut = ""
        mevcut += ("\n\n" if mevcut else "") + paragraf
    if mevcut:
        parcalar.append(mevcut)
    return parcalar


def ozetle(istemci, metin, temperature, model=MODEL, prompt=SISTEM_PROMPTU):
    yanit = istemci.chat.completions.create(
        model=model,
        temperature=temperature,
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": metin},
        ],
    )
    icerik = (yanit.choices[0].message.content or "").strip()
    if not icerik:
        raise RuntimeError("model boş yanıt döndürdü; tekrar deneyin veya başka bir model seçin")
    return icerik


def uzun_ozetle(istemci, metin, temperature, model=MODEL, ara_ozet=False):
    """Kısa metni doğrudan, uzun metni parça parça özetleyip özetleri birleştirerek özetler.

    ara_ozet=True: metin zaten parça özetlerinin birleşimidir, birleştirme promptu kullanılır."""
    parcalar = parcala(metin)
    prompt = BIRLESTIRME_PROMPTU if ara_ozet else SISTEM_PROMPTU
    if len(parcalar) == 1:
        return ozetle(istemci, metin, temperature, model, prompt)
    ara = []
    for i, p in enumerate(parcalar, 1):
        print(f"Parça {i}/{len(parcalar)} özetleniyor...", file=sys.stderr)
        ara.append(ozetle(istemci, p, temperature, model, prompt))
    birlesik = "\n\n".join(ara)
    if len(birlesik) >= len(metin):  # özetler kısalmadıysa sonsuz döngüyü önle
        return ozetle(istemci, birlesik, temperature, model, BIRLESTIRME_PROMPTU)
    return uzun_ozetle(istemci, birlesik, temperature, model, ara_ozet=True)  # çok uzunsa tekrar parçala


def main():
    ap = argparse.ArgumentParser(description="Ders notu özetleyici")
    ap.add_argument("girdi", help="Özetlenecek .txt dosyası (UTF-8)")
    ap.add_argument("-o", "--cikti", help="Çıktı dosyası (verilmezse ekrana yazar)")
    ap.add_argument("-t", "--temperature", type=float, default=0.3,
                    help="0-1 arası (varsayılan 0.3)")
    ap.add_argument("-m", "--model", default=MODEL)
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")  # Windows'ta yönlendirilen çıktıda Türkçe karakterler bozulmasın

    if not 0 <= args.temperature <= 1:
        sys.exit("Hata: temperature 0 ile 1 arasında olmalı.")
    if not os.path.isfile(args.girdi):
        sys.exit(f"Hata: dosya bulunamadı: {args.girdi}")
    try:
        metin = oku(args.girdi)
    except UnicodeDecodeError:
        sys.exit("Hata: dosya UTF-8 değil. Dosyayı UTF-8 olarak kaydedin.")
    if not metin:
        sys.exit("Hata: dosya boş, özetlenecek bir şey yok.")
    if not os.environ.get("GROQ_API_KEY"):
        sys.exit("Hata: GROQ_API_KEY ortam değişkeni tanımlı değil.")

    try:
        ozet = uzun_ozetle(Groq(), metin, args.temperature, args.model)
    except groq.NotFoundError:
        sys.exit(f"Hata: '{args.model}' modeli bu API anahtarıyla bulunamadı. "
                 "Kullanılabilir modelleri README'deki komutla listeleyip .env dosyasına GROQ_MODEL=... ekleyin.")
    except (groq.APIError, RuntimeError) as e:
        sys.exit(f"Hata: {e}")
    if args.cikti:
        yaz(args.cikti, ozet)
        print(f"Özet yazıldı: {args.cikti}")
    else:
        print(ozet)


if __name__ == "__main__":
    main()
