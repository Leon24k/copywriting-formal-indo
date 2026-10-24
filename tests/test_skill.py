"""Uji cepat: python tests/test_skill.py   (atau pytest)"""

import datetime
import sys
import tempfile
from pathlib import Path

AKAR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(AKAR / "scripts"))

from build_docx import bangun  # noqa: E402
from lint import Lint, baca_baris  # noqa: E402
from terbilang import kepala_tanggal, rupiah, terbilang, terbilang_teks  # noqa: E402


def test_terbilang():
    kasus = {0: "nol", 1: "satu", 11: "sebelas", 12: "dua belas", 20: "dua puluh", 100: "seratus",
             111: "seratus sebelas", 1000: "seribu", 1001: "seribu satu", 2026: "dua ribu dua puluh enam",
             1_500_000: "satu juta lima ratus ribu", 1_000_000_000: "satu miliar",
             250_000_000_000_000: "dua ratus lima puluh triliun"}
    for n, h in kasus.items():
        assert terbilang(n) == h, (n, terbilang(n))
    assert terbilang_teks("12,5") == "dua belas koma lima"
    assert terbilang_teks("5.000.000,00") == "lima juta"
    assert rupiah(5_000_000) == "Rp5.000.000,00 (lima juta rupiah)"
    assert kepala_tanggal(datetime.date(2026, 10, 24)).startswith("Sabtu, tanggal 24 (dua puluh empat)")


def _kode(teks):
    return {(t[2], t[3]) for t in Lint(teks.splitlines()).jalankan()}


def test_lint_menangkap_galat():
    naskah = "\n".join([
        "Pada hari ini, Senin, tanggal 24 bulan Oktober tahun 2026, PT A selanjutnya disebut PIHAK PERTAMA.",
        "Nilai Rp5.000.000,00 (lima ratus ribu rupiah), bermaterai cukup, di tanda tangani pihak pertama.",
        "### Pasal 1",
        "(1) satu.",
        "(3) loncat.",
        "### Pasal 3",
        "Menimbang | a. Bahwa salah;",
        "Mengingat | 1. Peraturan Pemerintah Nomor 1 Tahun 2020;",
        "| 2. Undang-Undang Nomor 2 Tahun 2019;",
        "KESATU | x",
        "KETIGA | Keputusan ini mulai berlaku pada tanggal ditetapkan.",
    ])
    kode = _kode(naskah)
    for harap in [("GALAT", "HARI"), ("GALAT", "TERBILANG"), ("PERINGATAN", "KATA"),
                  ("PERINGATAN", "ISTILAH"), ("GALAT", "PASAL"), ("GALAT", "SK")]:
        assert harap in kode, (harap, kode)
    pesan = " ".join(t[4] for t in Lint(naskah.splitlines()).jalankan())
    assert "hierarki" in pesan and "KETIGA seharusnya KEDUA" in pesan


def test_lint_tidak_positif_palsu():
    bersih = "\n".join([
        "Pada hari ini, Sabtu, tanggal 24 (dua puluh empat) bulan Oktober tahun 2026 (dua ribu dua puluh enam).",
        "Nilai Rp5.000.000,00 (lima juta rupiah) dibayar dalam 30 (tiga puluh) hari, rangkap 2 (dua).",
        "Ketentuan Pasal 1266 dan Pasal 1267 Kitab Undang-Undang Hukum Perdata dikesampingkan.",
        "Penjelasan tak perlu diulang besok; wanprestasi tetap sah.",
    ])
    assert not [t for t in Lint(bersih.splitlines()).jalankan() if t[2] != "INFO"]


def test_lint_spesifikasi_dan_gaya():
    naskah = "\n".join([
        "KF-001 | Sistem akan menampilkan saldo dengan cepat. | Wajib Ada",
        "KF-001 | Sistem harus menyimpan data. | Wajib Ada",
        "KNF-001 | Sistem harus mengirim notifikasi paling cepat 1 menit setelah transaksi. | Kinerja",
        "Petugas melakukan pengecekan pada pukul 09:00 WIB dan data di akses.",
        "Tim memakai *backup* harian dan skrip `backup_db.sh`.",
    ])
    temuan = Lint(naskah.splitlines()).jalankan()
    pesan = " | ".join(t[4] for t in temuan)
    assert "ID KF-001 sudah dipakai" in pesan
    assert "'harus', bukan 'akan'" in pesan and "'cepat' tidak terukur" in pesan
    assert not any(t[0] == 3 and t[3] == "SPEK" and t[2] != "INFO" for t in temuan), "paling cepat = frasa baku"
    for kata in ("melakukan pengecekan", "pukul 09:00", "di akses"):
        assert kata in pesan, kata
    assert not any(t[0] == 5 for t in temuan), "istilah miring & kode tidak ditandai"


def test_contoh_readme():
    """Perbandingan sebelum/sesudah di README harus tetap benar."""
    contoh = AKAR / "examples"
    assert len(Lint(baca_baris(contoh / "sebelum.md")).jalankan()) >= 20
    for nama in ("sesudah.md", "sop-backup-core-banking.md"):
        assert not Lint(baca_baris(contoh / nama)).jalankan(), nama


def test_semua_template_build_dan_lint():
    with tempfile.TemporaryDirectory() as tmp:
        for tpl in sorted((AKAR / "templates").glob("*.md")):
            temuan = Lint(baca_baris(tpl), isian=False).jalankan()
            galat = [t for t in temuan if t[2] in ("GALAT", "PERINGATAN")]
            assert not galat, (tpl.name, galat)
            out = Path(tmp) / (tpl.stem + ".docx")
            bangun(tpl.read_text(encoding="utf-8"), tpl.parent).save(out)
            assert out.stat().st_size > 5000, tpl.name
            # .docx hasil build dapat dibaca balik oleh lint
            assert not [t for t in Lint(baca_baris(out), isian=False).jalankan() if t[2] == "GALAT"], tpl.name


if __name__ == "__main__":
    for nama, fn in list(globals().items()):
        if nama.startswith("test_"):
            fn()
            print("OK ", nama)
