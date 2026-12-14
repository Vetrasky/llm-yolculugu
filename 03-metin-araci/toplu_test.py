"""Tek komutla: ornekler/girdi_*.txt özetlenir, temperature deneyi yapılır, README'deki örnek çıktılar güncellenir."""
import glob
import os
import re
import sys

import groq
from groq import Groq

from arac import MODEL, oku, ozetle, uzun_ozetle, yaz

KLASOR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ornekler")
README = os.path.join(os.path.dirname(os.path.abspath(__file__)), "README.md")
SICAKLIKLAR = [0, 0.5, 1]
YARATICI_PROMPT = "Aşağıdaki ders notundaki konuyu merkez alan, 4-5 cümlelik yaratıcı bir kısa hikâye yaz."


def yaratici(istemci, metin, temperature):
    yanit = istemci.chat.completions.create(
        model=MODEL,
        temperature=temperature,
        messages=[{"role": "system", "content": YARATICI_PROMPT},
                  {"role": "user", "content": metin}],
    )
    return yanit.choices[0].message.content.strip()


def main():
    if not os.environ.get("GROQ_API_KEY"):
        sys.exit("Hata: GROQ_API_KEY ortam değişkeni tanımlı değil.")
    istemci = Groq()
    girdiler = sorted(glob.glob(os.path.join(KLASOR, "girdi_*.txt")))

    cikti = {}
    for yol in girdiler:
        no = re.search(r"girdi_(\w+)\.txt", yol).group(1)
        cikti[no] = uzun_ozetle(istemci, oku(yol), 0.3)
        yaz(os.path.join(KLASOR, f"cikti_{no}.txt"), cikti[no])
        print(f"cikti_{no}.txt yazıldı")

    metin = oku(os.path.join(KLASOR, "girdi_1.txt"))
    satirlar = ["# Temperature deneyi (girdi_1.txt)\n"]
    for t in SICAKLIKLAR:
        satirlar.append(f"## temperature = {t}\n\n### Özet\n\n{ozetle(istemci, metin, t)}\n")
        satirlar.append(f"### Yaratıcı yazım\n\n{yaratici(istemci, metin, t)}\n")
    yaz(os.path.join(KLASOR, "deney.md"), "\n".join(satirlar))
    print("deney.md yazıldı")

    with open(README, encoding="utf-8") as f:
        readme = f.read()
    for i, no in enumerate(["1", "2"], start=1):
        blok = f"```\n{cikti[no]}\n```"
        readme = re.sub(rf"(<!--ORNEK{i}-->).*?(<!--/ORNEK{i}-->)",
                        lambda m: f"{m.group(1)}\n{blok}\n{m.group(2)}", readme, flags=re.S)
    with open(README, "w", encoding="utf-8") as f:
        f.write(readme)
    print("README.md güncellendi")


if __name__ == "__main__":
    try:
        main()
    except groq.NotFoundError:
        sys.exit(f"Hata: '{MODEL}' modeli bu API anahtarıyla bulunamadı. "
                 "Modelleri listeleyip .env dosyasına GROQ_MODEL=... ekleyin.")
    except (groq.APIError, RuntimeError) as e:
        sys.exit(f"Hata: {e}")
