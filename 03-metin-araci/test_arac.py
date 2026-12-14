"""Kenar durumu testleri (API çağrısı yapmaz): pip install -r requirements-dev.txt && pytest test_arac.py"""
import subprocess
import sys
from types import SimpleNamespace

import pytest

import arac


class SahteIstemci:
    def __init__(self):
        self.cagri = 0
        self.chat = SimpleNamespace(completions=SimpleNamespace(create=self._create))

    def _create(self, **kw):
        self.cagri += 1
        icerik = "ÖZET " + kw["messages"][1]["content"][:20]
        return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=icerik))])


def calistir(*argv, env_anahtar=True):
    env = {"PATH": "/usr/bin:/bin", "GROQ_API_KEY": "x" if env_anahtar else ""}
    return subprocess.run([sys.executable, "arac.py", *argv], capture_output=True, text=True, env=env)


def test_bos_dosya(tmp_path):
    f = tmp_path / "bos.txt"
    f.write_text("  \n", encoding="utf-8")
    r = calistir(str(f))
    assert r.returncode != 0 and "boş" in r.stderr


def test_olmayan_dosya():
    assert "bulunamadı" in calistir("yok.txt").stderr


def test_utf8_degil(tmp_path):
    f = tmp_path / "x.txt"
    f.write_bytes("şğı".encode("cp1254"))
    assert "UTF-8" in calistir(str(f)).stderr


def test_anahtar_yok(tmp_path):
    f = tmp_path / "x.txt"
    f.write_text("merhaba", encoding="utf-8")
    assert "GROQ_API_KEY" in calistir(str(f), env_anahtar=False).stderr


def test_gecersiz_temperature(tmp_path):
    f = tmp_path / "x.txt"
    f.write_text("merhaba", encoding="utf-8")
    assert "0 ile 1" in calistir(str(f), "-t", "5").stderr


def test_parcala_siniri():
    metin = "\n\n".join(["a" * 2500] * 5) + "\n\n" + "b" * 15000
    parcalar = arac.parcala(metin)
    assert all(len(p) <= arac.PARCA_BOYUTU for p in parcalar)
    assert "".join(parcalar).count("b") == 15000


def test_kisa_metin_tek_cagri():
    ist = SahteIstemci()
    arac.uzun_ozetle(ist, "kısa metin", 0.3)
    assert ist.cagri == 1


def test_uzun_metin_parcali_ve_biter():
    ist = SahteIstemci()
    sonuc = arac.uzun_ozetle(ist, "x" * 60000, 0.3)
    assert sonuc.startswith("ÖZET") and ist.cagri > 2


def test_birlestirme_promptu_son_adimda_kullanilir():
    prompts = []

    class Kayit(SahteIstemci):
        def _create(self, **kw):
            prompts.append(kw["messages"][0]["content"])
            return super()._create(**kw)

    arac.uzun_ozetle(Kayit(), "\n\n".join(["a" * 5000] * 3), 0.3)
    assert prompts[:3] == [arac.SISTEM_PROMPTU] * 3
    assert prompts[-1] == arac.BIRLESTIRME_PROMPTU


def test_bos_model_yaniti_hata_verir():
    ist = SahteIstemci()
    ist.chat.completions.create = lambda **kw: SimpleNamespace(
        choices=[SimpleNamespace(message=SimpleNamespace(content=None))])
    with pytest.raises(RuntimeError):
        arac.ozetle(ist, "metin", 0.3)
