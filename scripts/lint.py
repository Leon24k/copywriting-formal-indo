#!/usr/bin/env python3
"""Pemeriksa naskah/dokumen hukum Indonesia. Menerima .md (naskah) atau .docx.

    python lint.py naskah.md [--tanpa-isian]

Memeriksa:
  KATA      bentuk tidak baku / frasa salah (data/kata.tsv + data/kustom.tsv)
  TERBILANG angka tidak cocok dengan huruf dalam kurung: 5.000.000 (lima ratus ribu)
  HARI      nama hari tidak cocok dengan tanggal: Senin, 24 Oktober 2026
  PASAL     nomor pasal/ayat loncat, rujukan ke pasal yang tidak ada
  ISTILAH   istilah definisi ("selanjutnya disebut X") ditulis dengan kapitalisasi lain
  SK        konsiderans tanpa "bahwa", urutan diktum KESATU, KEDUA, ...
  ISIAN     sisa placeholder [ ... ], titik-titik, XXX (matikan dengan --tanpa-isian)

Keluaran: baris:kolom TINGKAT KODE pesan. Exit 1 jika ada GALAT.
"""

import argparse
import csv
import datetime
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from terbilang import BULAN, HARI, KATA_BILANGAN, terbilang_teks  # noqa: E402

DATA = Path(__file__).parent.parent / "data"
DIKTUM = ["KESATU", "KEDUA", "KETIGA", "KEEMPAT", "KELIMA", "KEENAM", "KETUJUH",
          "KEDELAPAN", "KESEMBILAN", "KESEPULUH", "KESEBELAS", "KEDUA BELAS",
          "KETIGA BELAS", "KEEMPAT BELAS", "KELIMA BELAS"]
RANTAI_PASAL = re.compile(r"^(?:\s*(?:,|dan|atau|sampai dengan|jo\.)\s*Pasal\s+\d+[A-Z]?(?:\s+ayat\s+\(\d+\))?(?:\s+huruf\s+[a-z])?)*")
UU_LUAR = re.compile(r"\s+(?:Undang|UU\b|KUH|Kitab|Peraturan|PP\b|Perpres|Permen|HIR|RBg|Keputusan|Instruksi|SEMA|Perma)")


def muat_kata():
    aturan = []
    for nama in ("kata.tsv", "kustom.tsv"):
        f = DATA / nama
        if not f.exists():
            continue
        with open(f, encoding="utf-8", newline="") as fh:
            for row in csv.reader(fh, delimiter="\t"):
                if not row or row[0].startswith("#") or len(row) < 2:
                    continue
                salah, benar = row[0], row[1]
                kategori = row[2] if len(row) > 2 else ""
                catatan = row[3] if len(row) > 3 else ""
                pola = salah[3:] if salah.startswith("re:") else r"(?<!\w)" + re.escape(salah) + r"(?!\w)"
                tingkat = "INFO" if kategori == "gaya" else "PERINGATAN"
                aturan.append((re.compile(pola, re.IGNORECASE), tingkat, benar, catatan))
    return aturan


def baca_baris(path: Path):
    """Daftar baris teks. .docx: paragraf & baris tabel (sel digabung ' | ') sesuai urutan."""
    if path.suffix.lower() != ".docx":
        teks = path.read_text(encoding="utf-8")
        baris = teks.splitlines()
        if teks.startswith("---"):  # buang frontmatter, pertahankan nomor baris
            akhir = next((i for i, b in enumerate(baris[1:], 1) if b.strip() == "---"), 0)
            baris = [""] * (akhir + 1) + baris[akhir + 1:]
        hasil, dalam_kode = [], False
        for b in baris:  # komentar %% dan isi blok kode ``` tidak diperiksa
            if b.strip().startswith("```"):
                dalam_kode = not dalam_kode
                hasil.append("")
            else:
                hasil.append("" if dalam_kode or b.strip().startswith("%%") else b)
        return hasil
    from docx import Document
    from docx.table import Table
    from docx.text.paragraph import Paragraph
    doc = Document(str(path))
    hasil = []
    for el in doc.element.body.iterchildren():
        if el.tag.endswith("}p"):
            hasil.append(_teks(Paragraph(el, doc)))
        elif el.tag.endswith("}tbl"):
            for row in Table(el, doc).rows:
                sel = ["\n".join(_teks(q) for q in c.paragraphs).strip() for c in row.cells]
                isi = sel[-1].split("\n") if sel else [""]
                hasil.append(" | ".join(sel[:-1] + [isi[0]]))
                hasil.extend(isi[1:])
    return hasil


MONO = {"Consolas", "Courier New", "Courier", "Lucida Console", "Cascadia Mono"}


def _teks(paragraf):
    """Teks paragraf .docx dengan penanda naskah: miring -> *x*, monospasi -> `x`,
    supaya aturan istilah asing dan kode berlaku sama seperti pada naskah .md."""
    keluar = []
    for r in paragraf.runs:
        t = r.text
        if not t.strip():
            keluar.append(t)
        elif r.font.name in MONO:
            keluar.append(f"`{t}`")
        elif r.italic:
            keluar.append(f"*{t}*")
        else:
            keluar.append(t)
    return "".join(keluar) or paragraf.text


ID_KEB = re.compile(r"\b(KF|KNF|FR|NFR|NF|REQ|KB|BR|AB|UC|KT)-(\d+)\b")
KEB_SISTEM = {"KF", "KNF", "FR", "NFR", "NF", "REQ"}
TAK_TERUKUR = re.compile(r"\b(?<!paling )(cepat|mudah|optimal|memadai|efisien|signifikan|selalu|tidak pernah|"
                         r"sebisa mungkin|jika memungkinkan|dan lain-lain|dll|user friendly|ramah pengguna|"
                         r"secepatnya|sesegera mungkin)\b", re.IGNORECASE)


class Lint:
    def __init__(self, baris, isian=True):
        self.baris = baris
        self.isian = isian
        self.temuan = []

    def lapor(self, no, kol, tingkat, kode, pesan):
        self.temuan.append((no, kol, tingkat, kode, pesan))

    def jalankan(self):
        aturan = muat_kata()
        for no, b in enumerate(self.baris, 1):
            b = re.sub(r"`[^`]*`", lambda m: " " * len(m.group(0)), b)  # kode sebaris
            for pola, tingkat, benar, catatan in aturan:
                for m in pola.finditer(b):
                    pesan = f"'{m.group(0)}' -> {benar}" + (f"  ({catatan})" if catatan else "")
                    self.lapor(no, m.start() + 1, tingkat, "KATA", pesan)
            self.cek_terbilang(no, b)
            self.cek_hari(no, b)
            if self.isian:
                self.cek_isian(no, b)
        self.cek_pasal()
        self.cek_istilah()
        self.cek_sk()
        self.cek_kontrak()
        self.cek_spesifikasi()
        return sorted(self.temuan)

    def _cari(self, pola):
        """(no_baris, kolom) kemunculan pertama pola, atau None."""
        for no, b in enumerate(self.baris, 1):
            m = re.search(pola, b, re.IGNORECASE)
            if m:
                return no, m.start() + 1
        return None

    def cek_kontrak(self):
        """Cacat yang ditemukan berulang pada perjanjian nyata (jenis/kontrak.md). Hanya untuk naskah berpasal."""
        if not self._cari(r"^\s*#*\s*Pasal\s+\d+\s*$") or not self._cari(r"\bperjanjian\b|\bkontrak\b"):
            return
        p = self._cari(r"PIHAK KESATU")
        if p and self._cari(r"PIHAK PERTAMA"):
            self.lapor(*p, "PERINGATAN", "KONTRAK", "PIHAK KESATU dan PIHAK PERTAMA dipakai bersamaan; pilih satu")
        p = self._cari(r"\b1266\b")
        if p and not self._cari(r"\b1267\b"):
            self.lapor(*p, "PERINGATAN", "KONTRAK", "mengesampingkan Pasal 1266 tanpa Pasal 1267 KUHPerdata")
        p = self._cari(r"\bdenda\b")
        if p and not self._cari(r"denda[^.]{0,200}\bpaling banyak\b|\bpaling banyak\b[^.]{0,200}denda|batas (maksimum|maksimal|tertinggi)"):
            self.lapor(*p, "PERINGATAN", "KONTRAK", "denda tanpa batas maksimum (Pasal 1309 KUHPerdata: hakim dapat mengurangi)")
        p = self._cari(r"keadaan kahar|keadaan memaksa|force majeure|force majeur")
        if p and not self._cari(r"^\s*#*\s*(KEADAAN KAHAR|KEADAAN MEMAKSA|FORCE MAJEURE)"):
            self.lapor(*p, "PERINGATAN", "KONTRAK", "keadaan kahar disebut tetapi tidak diatur dalam pasal tersendiri")
        if self._cari(r"^\s*#*\s*(ADDENDUM|AMANDEMEN|NOTA KESEPAHAMAN|KESEPAKATAN BERSAMA|MEMORANDUM)\b"):
            return  # forum & hukum ikut perjanjian induk / MoU sengaja tidak mengatur sengketa
        if not self._cari(r"Pengadilan (Negeri|Hubungan Industrial)|arbitrase|\bBANI\b"):
            self.lapor(1, 1, "PERINGATAN", "KONTRAK", "tidak ada forum penyelesaian sengketa (pengadilan atau arbitrase)")
        elif self._cari(r"arbitrase|\bBANI\b") and self._cari(r"domisili[^.]{0,120}Pengadilan Negeri|Kepaniteraan Pengadilan Negeri"):
            self.lapor(*self._cari(r"arbitrase|\bBANI\b"), "PERINGATAN", "KONTRAK",
                       "domisili Pengadilan Negeri dan arbitrase sekaligus; pilih satu forum")
        p = self._cari(r"\bBANI\b")
        if p and not self._cari(r"Mampang|Wahana Graha|Sovereign|Pembaharuan"):
            self.lapor(*p, "INFO", "KONTRAK", "sebut BANI mana (dualisme sejak 2016), mis. alamat Wahana Graha, Mampang")
        if not self._cari(r"hukum (Negara )?(Republik )?Indonesia|hukum yang berlaku"):
            self.lapor(1, 1, "PERINGATAN", "KONTRAK", "tidak ada klausul hukum yang berlaku")

    def cek_terbilang(self, no, b):
        for m in re.finditer(r"(?<![\d/.,])(\d{1,3}(?:\.\d{3})+|\d+)(,\d+)?\s*%?\s*\(([^)]+)\)", b):
            huruf = " ".join(m.group(3).lower().replace("-", " ").split())
            kata = huruf.split()
            if not kata or kata[0] not in KATA_BILANGAN or re.search(r"[×x]\s*$", b[:m.start()]):
                continue  # bukan terbilang, atau ekspresi perkalian "3 × 24 (tiga kali dua puluh empat)"
            seharusnya = terbilang_teks(m.group(1) + (m.group(2) or ""))
            sisa = huruf[len(seharusnya):].split()
            if not huruf.startswith(seharusnya) or (sisa and sisa[0] in KATA_BILANGAN):
                self.lapor(no, m.start() + 1, "GALAT", "TERBILANG",
                           f"{m.group(1)}{m.group(2) or ''} tertulis '({m.group(3)})', seharusnya '{seharusnya}'")

    def cek_hari(self, no, b):
        pola = (r"\b(" + "|".join(HARI) + r")\b,?\s*(?:tanggal\s+)?(\d{1,2})(?:\s*\([^)]*\))?\s*"
                r"(?:bulan\s+)?(" + "|".join(BULAN) + r")\s+(?:tahun\s+)?(\d{4})")
        for m in re.finditer(pola, b, re.IGNORECASE):
            try:
                bulan = [x.lower() for x in BULAN].index(m.group(3).lower()) + 1
                d = datetime.date(int(m.group(4)), bulan, int(m.group(2)))
            except ValueError:
                self.lapor(no, m.start() + 1, "GALAT", "HARI", f"tanggal tidak ada: {m.group(0)}")
                continue
            if HARI[d.weekday()].lower() != m.group(1).lower():
                self.lapor(no, m.start() + 1, "GALAT", "HARI",
                           f"{d.isoformat()} jatuh pada hari {HARI[d.weekday()]}, bukan {m.group(1)}")

    def cek_isian(self, no, b):
        for m in re.finditer(r"(?<!\[)\[(?!\[|ttd\]|meterai\])[^\]\n]{1,80}\](?!\])|\.{5,}|…{2,}|\bX{3,}\b|\{\{", b):
            self.lapor(no, m.start() + 1, "INFO", "ISIAN", f"isian belum diisi: {m.group(0)[:40]}")

    def cek_pasal(self):
        pasal = []  # (no_baris, nomor)
        ayat_terakhir = 0
        for no, b in enumerate(self.baris, 1):
            s = b.strip().lstrip("#").strip()
            m = re.fullmatch(r"Pasal\s+(\d+)", s)
            if m:
                n = int(m.group(1))
                harap = pasal[-1][1] + 1 if pasal else 1
                if n != harap:
                    self.lapor(no, 1, "GALAT", "PASAL", f"Pasal {n} seharusnya Pasal {harap}")
                pasal.append((no, n))
                ayat_terakhir = 0
                continue
            m = re.match(r"\((\d+)\)\s", b)  # ayat hanya pada level teratas (tanpa indentasi)
            if m and pasal:
                n = int(m.group(1))
                if n != ayat_terakhir + 1:
                    self.lapor(no, 1, "GALAT", "PASAL", f"ayat ({n}) seharusnya ({ayat_terakhir + 1})")
                ayat_terakhir = n
        if not pasal:
            return
        maks = max(n for _, n in pasal)
        for no, b in enumerate(self.baris, 1):
            if re.fullmatch(r"#*\s*Pasal\s+\d+", b.strip()):
                continue
            for m in re.finditer(r"\bPasal\s+(\d+)\b((?:\s+ayat\s+\(\d+\))?(?:\s+huruf\s+[a-z])?)", b):
                ekor = RANTAI_PASAL.sub("", b[m.end():m.end() + 120])  # "dan Pasal 1267 KUHPerdata"
                if int(m.group(1)) > maks and not UU_LUAR.match(ekor):
                    self.lapor(no, m.start() + 1, "PERINGATAN", "PASAL",
                               f"rujukan {m.group(0)} padahal pasal terakhir Pasal {maks} "
                               f"(abaikan jika merujuk peraturan lain)")

    def cek_istilah(self):
        istilah = set()
        pola = r"selanjutnya\s+(?:secara\s+bersama-sama\s+)?(?:disebut|disingkat)\s+(?:sebagai\s+)?[\"“]?([A-Z][\w-]*(?:\s+[A-Z][\w-]*)*)"
        for b in self.baris:
            istilah.update(m.group(1).strip() for m in re.finditer(pola, b))
        for t in istilah:
            if len(t) < 3 or " " not in t and t.isupper() and len(t) <= 4:
                continue  # singkatan pendek (PT, CV) terlalu rawan positif palsu
            for no, b in enumerate(self.baris, 1):
                b = re.sub(r"\[[^\]]*\]", lambda x: " " * len(x.group(0)), b)  # abaikan [PLACEHOLDER]
                for m in re.finditer(r"(?<!\w)" + re.escape(t) + r"(?!\w)", b, re.IGNORECASE):
                    awal_kalimat = m.start() == 0 or b[:m.start()].rstrip().endswith((".", ":"))
                    if m.group(0) != t and not (awal_kalimat and m.group(0)[0].isupper()):
                        self.lapor(no, m.start() + 1, "PERINGATAN", "ISTILAH",
                                   f"'{m.group(0)}' -> '{t}' (istilah definisi wajib ditulis konsisten)")

    def cek_sk(self):
        mode = None
        diktum = []      # [no_baris, label, teks]
        mengingat = []   # (no_baris, peringkat, tahun, teks)
        for no, b in enumerate(self.baris, 1):
            kepala = re.match(r"\s*([A-Za-z ]+?)\s*(?:\|\s*:?\s*\||\||:)", b)
            label = kepala.group(1).strip() if kepala else ""
            isi = b.split("|")[-1].strip() if "|" in b else b.strip()
            if label in ("Menimbang", "Mengingat", "Memperhatikan", "Menetapkan"):
                mode = label
            elif label in DIKTUM or label == "PERTAMA":
                mode = "diktum"
                if label == "PERTAMA":
                    self.lapor(no, 1, "PERINGATAN", "SK", "diktum keputusan memakai KESATU, bukan PERTAMA")
                else:
                    diktum.append([no, label, ""])
            elif label:
                mode = None
            if mode == "diktum" and diktum:
                diktum[-1][2] += " " + isi
            elif mode == "Menimbang":
                m = re.match(r"[a-z]\.\s+(\S+)", isi) or (label == "Menimbang" and re.match(r"(\S+)", isi))
                if m and m.group(1) != "bahwa":
                    self.lapor(no, 1, "GALAT", "SK", "butir Menimbang diawali 'bahwa' (huruf kecil)")
            elif mode == "Mengingat" and isi:
                teks = re.sub(r"^\d+\.\s+", "", isi)
                if re.match(r"(Surat|Nota|Notulen|Hasil|Risalah|Berita Acara|Instruksi|Memo)\b", teks):
                    self.lapor(no, 1, "PERINGATAN", "SK",
                               "surat/notulen/hasil rapat bukan dasar hukum; pindahkan ke Memperhatikan")
                if re.match(r"Undang-Undang Republik Indonesia", teks):
                    self.lapor(no, 1, "PERINGATAN", "SK", "di Mengingat tulis 'Undang-Undang Nomor', tanpa 'Republik Indonesia' (Lampiran II butir 45)")
                tahun = re.search(r"Tahun (\d{4})", teks)
                mengingat.append((no, _peringkat(teks), int(tahun.group(1)) if tahun else 0, teks[:50]))
        for i, (no, label, _) in enumerate(diktum):
            if i < len(DIKTUM) and label != DIKTUM[i]:
                self.lapor(no, 1, "GALAT", "SK", f"diktum {label} seharusnya {DIKTUM[i]}")
        if diktum:
            for no, label, teks in diktum[:-1]:
                if "mulai berlaku" in teks:
                    self.lapor(no, 1, "GALAT", "SK", f"klausul mulai berlaku harus diktum terakhir, bukan {label}")
            if "berlaku" not in diktum[-1][2]:
                self.lapor(diktum[-1][0], 1, "PERINGATAN", "SK",
                           "diktum terakhir lazimnya '... ini mulai berlaku pada tanggal ditetapkan.'")
        for (_, p1, t1, _), (no, p2, t2, teks) in zip(mengingat, mengingat[1:]):
            if p2 < p1:
                self.lapor(no, 1, "GALAT", "SK", f"urutan Mengingat menyalahi hierarki: '{teks}...' harus lebih atas")
            elif p2 == p1 and t1 and t2 and t2 < t1:
                self.lapor(no, 1, "PERINGATAN", "SK", f"jenis sama, urutkan kronologis (tahun {t2} sebelum {t1})")


    def cek_spesifikasi(self):
        """FSD/SRS/BRD: ID kebutuhan unik & konsisten; pernyataan memakai "harus", terukur."""
        definisi, lebar, awalan = {}, {}, set()
        for no, b in enumerate(self.baris, 1):
            for pre, angka in ID_KEB.findall(b):
                lebar.setdefault(pre, set()).add(len(angka))
                awalan.add(pre)
            m = re.match(r"\s*(?:\d+\.\s+)?" + ID_KEB.pattern + r"\s*(?:\||:|\s)", b)
            if not m:
                continue
            kode = f"{m.group(1)}-{m.group(2)}"
            if kode in definisi:
                self.lapor(no, 1, "GALAT", "SPEK", f"ID {kode} sudah dipakai pada baris {definisi[kode]}")
                continue
            definisi[kode] = no
            if m.group(1) not in KEB_SISTEM:
                continue
            sel = [x.strip() for x in b.split("|")]
            teks = sel[1] if len(sel) > 1 else b[m.end():]
            if re.search(r"\bakan\b", teks):
                self.lapor(no, 1, "PERINGATAN", "SPEK", f"{kode}: kebutuhan memakai 'harus', bukan 'akan'")
            if re.search(r"\bwajib\b", teks, re.IGNORECASE):
                self.lapor(no, 1, "INFO", "SPEK", f"{kode}: BSN PSN 08 memakai 'harus', bukan 'wajib', di spesifikasi")
            for t in TAK_TERUKUR.finditer(teks):
                self.lapor(no, 1, "PERINGATAN", "SPEK",
                           f"{kode}: '{t.group(0)}' tidak terukur/tidak dapat diuji; nyatakan dengan angka dan kondisi")
            if not re.search(r"\b(harus|tidak boleh|sebaiknya|boleh|dapat)\b", teks, re.IGNORECASE) \
                    and not re.fullmatch(r"[\[\]. ]*", teks.strip("[]. ") or ""):
                self.lapor(no, 1, "INFO", "SPEK", f"{kode}: pernyataan kebutuhan tanpa kata modal (harus/tidak boleh/sebaiknya/boleh)")
        for pre, lebar_set in lebar.items():
            if len(lebar_set) > 1:
                self.lapor(1, 1, "INFO", "SPEK", f"nomor {pre}- tidak berlebar tetap ({sorted(lebar_set)} digit)")
        if {"KF", "FR"} <= awalan or {"KNF", "NFR"} <= awalan:
            self.lapor(1, 1, "PERINGATAN", "SPEK", "dua skema ID dipakai bersamaan (KF/FR atau KNF/NFR); pilih satu")


# Hierarki Pasal 7-8 UU 12/2011; peringkat kecil = lebih tinggi.
HIERARKI = [
    (r"Undang-Undang Dasar", 0),
    (r"Kitab Undang-Undang|Undang-Undang|Peraturan Pemerintah Pengganti", 1),
    (r"Peraturan Pemerintah", 2),
    (r"Peraturan Presiden", 3),
    (r"Peraturan (Menteri|Badan|Lembaga|Kepala|Otoritas|Bank Indonesia|Mahkamah|Komisi|Arsip)", 4),
    (r"Peraturan Daerah Provinsi", 5),
    (r"Peraturan Gubernur", 5.5),
    (r"Peraturan Daerah (Kabupaten|Kota)", 6),
    (r"Peraturan (Bupati|Wali ?kota)", 6.5),
]


def _peringkat(teks):
    return next((p for pola, p in HIERARKI if re.match(pola, teks)), 7)


def main():
    ap = argparse.ArgumentParser(description="Lint dokumen hukum Indonesia (.md/.docx)")
    ap.add_argument("berkas", nargs="+")
    ap.add_argument("--tanpa-isian", action="store_true", help="jangan laporkan placeholder/isian kosong")
    a = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # konsol Windows
    galat = 0
    for berkas in a.berkas:
        temuan = Lint(baca_baris(Path(berkas)), isian=not a.tanpa_isian).jalankan()
        for no, kol, tingkat, kode, pesan in temuan:
            print(f"{berkas}:{no}:{kol}  {tingkat:<10} {kode:<9} {pesan}")
            galat += tingkat == "GALAT"
        if not temuan:
            print(f"{berkas}: bersih")
    sys.exit(1 if galat else 0)


if __name__ == "__main__":
    main()
