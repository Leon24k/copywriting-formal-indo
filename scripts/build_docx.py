#!/usr/bin/env python3
"""Ubah naskah (.md, sintaks: references/format-naskah.md) menjadi .docx siap pakai.
Dipakai untuk dokumen hukum, naskah dinas, dan dokumen teknis/korporat (SOP, FSD, TSD).

    python build_docx.py naskah.md [-o hasil.docx] [--pdf]

--pdf  : ikut membuat PDF lewat LibreOffice (soffice) bila terpasang, untuk pratinjau.
"""

import argparse
import math
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

KERTAS = {"A4": (21.0, 29.7), "F4": (21.0, 33.0)}  # F4 menurut ANRI 5/2021 & Lampiran II UU 12/2011

# margin: atas kanan bawah kiri (cm), urutan seperti CSS.
# keputusan/surat: ANRI 5/2021 Pasal 68-69, 76, 78 (atas >=2, kanan >=2, bawah >=2,5, kiri >=3).
PROFIL = {
    "kontrak": dict(kertas="A4", font="Bookman Old Style", ukuran=12, spasi=1.15,
                    margin="2.5 2.5 2.5 3", nomor_halaman="halaman", jarak=6),
    "keputusan": dict(kertas="F4", font="Bookman Old Style", ukuran=12, spasi=1.0,
                      margin="2 2 2.5 3", nomor_halaman="strip", jarak=6),
    "surat": dict(kertas="A4", font="Arial", ukuran=12, spasi=1.0,
                  margin="2 2 2.5 3", nomor_halaman="strip", jarak=6),
    # dokumen teknis/korporat (SOP, kebijakan, FSD/TSD): praktik umum, bukan standar resmi
    "dokumen": dict(kertas="A4", font="Arial", ukuran=11, spasi=1.15,
                    margin="2.5 2.5 2.5 2.5", nomor_halaman="halaman", jarak=6),
}
FONT_KODE = "Consolas"

LEBAR_PENANDA = 1.0  # cm, lebar kolom penanda "(1)", "a.", "1)" pada indentasi gantung
PENANDA = re.compile(r"^(\(\d+\)|\d+\.|\d+\)|[a-zA-Z]\.|[a-z]\)|[ivxlc]+\.|[-•])\s+(.*)$")
INLINE = re.compile(r"(`[^`]+`|\*\*.+?\*\*|__.+?__|\*.+?\*|<br>)")


# ---------------------------------------------------------------- utilitas XML

def _set_font(rpr_parent, nama):
    rpr = rpr_parent.get_or_add_rPr()
    fonts = rpr.find(qn("w:rFonts"))
    if fonts is None:
        fonts = OxmlElement("w:rFonts")
        rpr.insert(0, fonts)
    for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        fonts.set(qn(attr), nama)
    for attr in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
        fonts.attrib.pop(qn(attr), None)  # atribut tema mengalahkan nama font


def _field(paragraph, kode):
    """Sisipkan field Word (PAGE, NUMPAGES). Nilai diperbarui otomatis saat dibuka/dicetak."""
    run = paragraph.add_run()
    for tag, teks in (("begin", None), (None, kode), ("separate", None), (None, "1"), ("end", None)):
        if tag:
            el = OxmlElement("w:fldChar")
            el.set(qn("w:fldCharType"), tag)
            run._r.append(el)
        elif teks == kode:
            el = OxmlElement("w:instrText")
            el.set(qn("xml:space"), "preserve")
            el.text = f" {kode} "
            run._r.append(el)
        else:
            el = OxmlElement("w:t")
            el.text = teks
            run._r.append(el)
    return run


_URUT_TBLPR = ["tblStyle", "tblpPr", "tblOverlap", "bidiVisual", "tblStyleRowBandSize",
               "tblStyleColBandSize", "tblW", "jc", "tblCellSpacing", "tblInd", "tblBorders",
               "shd", "tblLayout", "tblCellMar", "tblLook", "tblCaption", "tblDescription"]


def _tbl_pr(table, tag, **attrs):
    """Sisipkan elemen tblPr menurut urutan skema OOXML (Word toleran, validator ketat tidak)."""
    tblpr = table._tbl.tblPr
    for lama in tblpr.findall(qn(f"w:{tag}")):
        tblpr.remove(lama)
    el = OxmlElement(f"w:{tag}")
    for k, v in attrs.items():
        el.set(qn(f"w:{k}"), str(v))
    sesudah = {qn(f"w:{t}") for t in _URUT_TBLPR[_URUT_TBLPR.index(tag) + 1:]}
    berikut = next((e for e in tblpr if e.tag in sesudah), None)
    if berikut is not None:
        berikut.addprevious(el)
    else:
        tblpr.append(el)
    return el


def _tanpa_garis(table):
    """Tabel tata letak (label, tanda tangan): tanpa garis & tanpa padding kiri agar sejajar teks."""
    garis = _tbl_pr(table, "tblBorders")
    for sisi in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{sisi}")
        e.set(qn("w:val"), "nil")
        garis.append(e)
    mar = _tbl_pr(table, "tblCellMar")
    for sisi, w in (("left", 0), ("right", 57)):  # 57 twip = 0,1 cm
        e = OxmlElement(f"w:{sisi}")
        e.set(qn("w:w"), str(w))
        e.set(qn("w:type"), "dxa")
        mar.append(e)


def _lebar_kolom(table, lebar_cm):
    """Lebar harus di tblW, tblGrid, dan tiap tcW; LibreOffice membaca tblGrid, Word membaca tcW.
    autofit=False sudah menulis tblLayout fixed."""
    table.autofit = False
    tblw = table._tbl.tblPr.find(qn("w:tblW"))
    tblw.set(qn("w:type"), "dxa")
    tblw.set(qn("w:w"), str(int(Cm(sum(lebar_cm)).twips)))
    for col, w in zip(table._tbl.tblGrid.findall(qn("w:gridCol")), lebar_cm):
        col.set(qn("w:w"), str(int(Cm(w).twips)))
    for row in table.rows:
        for cell, w in zip(row.cells, lebar_cm):
            cell.width = Cm(w)


def _arsir(el_pr, warna):
    """w:shd pada pPr/tcPr."""
    shd = OxmlElement("w:shd")
    for k, v in (("val", "clear"), ("color", "auto"), ("fill", warna)):
        shd.set(qn(f"w:{k}"), v)
    el_pr.append(shd)


def _garis_bawah(paragraph, tebal=12):
    ppr = paragraph._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    b = OxmlElement("w:bottom")
    for k, v in (("val", "single"), ("sz", tebal), ("space", 1), ("color", "000000")):
        b.set(qn(f"w:{k}"), str(v))
    bdr.append(b)
    ppr.append(bdr)


# ---------------------------------------------------------------- penulis paragraf

class Penulis:
    def __init__(self, cfg, basis: Path):
        self.cfg = cfg
        self.basis = basis
        self.doc = Document()
        self.nomor_judul = [0, 0, 0, 0]
        self.daftar_judul = []      # (level, teks) untuk daftar isi
        self.nomor_takarir = {"Tabel": 0, "Gambar": 0}
        self.p_daftar_isi = None
        self._siapkan()

    # -- setelan halaman & gaya
    def _siapkan(self):
        c = self.cfg
        k = c["kertas"].upper()
        lebar, tinggi = KERTAS[k] if k in KERTAS else (float(x.replace(",", ".")) for x in k.split("X"))
        atas, kanan, bawah, kiri = (float(x.replace(",", ".")) for x in c["margin"].split())
        s = self.doc.sections[0]
        s.page_width, s.page_height = Cm(lebar), Cm(tinggi)
        s.top_margin, s.right_margin, s.bottom_margin, s.left_margin = (Cm(atas), Cm(kanan), Cm(bawah), Cm(kiri))
        s.header_distance = s.footer_distance = Cm(1.0)
        self.lebar_teks = lebar - kanan - kiri

        normal = self.doc.styles["Normal"]
        normal.font.name = c["font"]
        normal.font.size = Pt(float(c["ukuran"]))
        _set_font(normal.element, c["font"])
        lang = OxmlElement("w:lang")
        lang.set(qn("w:val"), "id-ID")
        lang.set(qn("w:eastAsia"), "id-ID")
        normal.element.get_or_add_rPr().append(lang)
        pf = normal.paragraph_format
        pf.line_spacing = float(c["spasi"])
        pf.space_before = Pt(0)
        pf.space_after = Pt(float(c["jarak"]))
        pf.widow_control = True

        for lv, (tambah, sebelum) in enumerate(((3, 18), (1, 12), (0, 10), (0, 8)), 1):
            st = self.doc.styles[f"Heading {lv}"]
            st.font.name = c["font"]
            _set_font(st.element, c["font"])
            st.font.size = Pt(float(c["ukuran"]) + tambah)
            st.font.bold = True
            st.font.italic = lv == 4
            st.font.color.rgb = RGBColor(0, 0, 0)
            st.paragraph_format.space_before = Pt(sebelum)
            st.paragraph_format.space_after = Pt(6)
            st.paragraph_format.keep_with_next = True

        if c.get("judul"):
            self.doc.core_properties.title = c["judul"]
        if c.get("penulis"):
            self.doc.core_properties.author = c["penulis"]
        self._kaki_kepala(s)

    def _kaki_kepala(self, s):
        gaya = self.cfg["nomor_halaman"]
        if self.cfg.get("kepala") or self.cfg.get("klasifikasi"):
            # kepala dokumen: nomor/judul/versi di kiri, klasifikasi di kanan, bergaris bawah
            p = s.header.paragraphs[0]
            p.paragraph_format.tab_stops.add_tab_stop(Cm(self.lebar_teks), alignment=2)  # 2 = kanan
            kecil = Pt(max(8, float(self.cfg["ukuran"]) - 2))
            p.add_run(self.cfg.get("kepala", "")).font.size = kecil
            if self.cfg.get("klasifikasi"):
                r = p.add_run("\t" + self.cfg["klasifikasi"].upper())
                r.font.size, r.bold = kecil, True
            _garis_bawah(p, 6)
        if gaya == "strip":  # "- 2 -" di atas tengah, halaman pertama tanpa nomor
            s.different_first_page_header_footer = True
            p = s.header.paragraphs[0] if not s.header.paragraphs[0].runs else s.header.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.add_run("- ")
            _field(p, "PAGE")
            p.add_run(" -")
            self._isi_kaki(s.first_page_footer)  # kalau tidak, paraf hilang di halaman 1
        self._isi_kaki(s.footer)

    def _isi_kaki(self, kaki):
        c = self.cfg
        kecil = Pt(max(8, float(c["ukuran"]) - 2))
        gaya = c["nomor_halaman"]
        paraf = [x.strip() for x in c.get("paraf", "").split(",") if x.strip()]
        p = kaki.paragraphs[0]
        if paraf:
            t = kaki.add_table(rows=2, cols=len(paraf), width=Cm(2.6 * len(paraf)))
            t.style = "Table Grid"
            t.alignment = WD_TABLE_ALIGNMENT.RIGHT
            _lebar_kolom(t, [2.6] * len(paraf))
            for i, pihak in enumerate(paraf):
                pp = t.cell(0, i).paragraphs[0]
                pp.alignment = WD_ALIGN_PARAGRAPH.CENTER
                pp.paragraph_format.space_after = Pt(0)
                r = pp.add_run(f"Paraf {pihak}")
                r.font.size = Pt(7)
            t.rows[1].height = Cm(0.9)
            kaki._element.append(p._p)  # paragraf bawaan kaki dipindah ke bawah tabel
        if gaya in ("halaman", "angka"):
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            if gaya == "halaman":
                p.add_run("Halaman ").font.size = kecil
                _field(p, "PAGE").font.size = kecil
                p.add_run(" dari ").font.size = kecil
                _field(p, "NUMPAGES").font.size = kecil
            else:
                _field(p, "PAGE").font.size = kecil

    # -- paragraf
    def para(self, wadah=None):
        """Paragraf baru; untuk sel tabel, pakai ulang paragraf kosong bawaan sel."""
        wadah = wadah or self.doc
        if wadah is not self.doc:
            ps = wadah.paragraphs
            if len(ps) == 1 and not ps[0].runs and ps[0]._p.pPr is None:
                return ps[0]
        return wadah.add_paragraph()

    @staticmethod
    def runs(p, teks):
        for bagian in INLINE.split(teks):
            if not bagian:
                continue
            if bagian == "<br>":
                p.add_run().add_break()
            elif bagian.startswith("`") and bagian.endswith("`") and len(bagian) > 2:
                r = p.add_run(bagian[1:-1])
                r.font.name = FONT_KODE
                _set_font(r._r, FONT_KODE)
            elif bagian.startswith("**") and bagian.endswith("**") and len(bagian) > 4:
                p.add_run(bagian[2:-2]).bold = True
            elif bagian.startswith("__") and bagian.endswith("__") and len(bagian) > 4:
                p.add_run(bagian[2:-2]).underline = True
            elif bagian.startswith("*") and bagian.endswith("*") and len(bagian) > 2:
                p.add_run(bagian[1:-1]).italic = True
            else:
                p.add_run(bagian)
        return p

    def baris(self, baris, wadah=None, rata=WD_ALIGN_PARAGRAPH.JUSTIFY):
        """Satu baris naskah biasa / butir berpenanda / lanjutan berindentasi."""
        isi = baris.lstrip(" \t")
        lekuk = len(baris[: len(baris) - len(isi)].expandtabs(4))
        level = math.ceil(lekuk / 4)
        p = self.para(wadah)
        p.alignment = rata
        pf = p.paragraph_format
        m = PENANDA.match(isi)
        if m:
            kiri = (level + 1) * LEBAR_PENANDA
            pf.left_indent = Cm(kiri)
            pf.first_line_indent = Cm(-LEBAR_PENANDA)
            pf.tab_stops.add_tab_stop(Cm(kiri))
            penanda = "–" if m.group(1) in ("-", "•") else m.group(1)
            p.add_run(penanda + "\t")
            self.runs(p, m.group(2))
        else:
            if level:
                pf.left_indent = Cm(level * LEBAR_PENANDA)
            elif self.cfg.get("indentasi_awal"):
                pf.first_line_indent = Cm(float(self.cfg["indentasi_awal"]))
            self.runs(p, isi)
        return p

    def judul(self, teks, level):
        p = self.para()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT if level == 4 else WD_ALIGN_PARAGRAPH.CENTER
        pf = p.paragraph_format
        pf.keep_with_next = True
        if level == 3:
            pf.space_before = Pt(12)
        self.runs(p, teks)
        for r in p.runs:
            r.bold = True
            if level == 1:
                r.font.size = Pt(float(self.cfg["ukuran"]) + 2)
        if level == 1 and not self.cfg.get("judul"):
            self.doc.core_properties.title = re.sub(r"[*_]", "", teks)
        return p

    def judul_bernomor(self, teks, level, bernomor=True):
        """Heading Word (Heading 1-4) untuk dokumen teknis; masuk daftar isi."""
        if bernomor:
            self.nomor_judul[level - 1] += 1
            for i in range(level, 4):
                self.nomor_judul[i] = 0
            nomor = ".".join(str(n) for n in self.nomor_judul[:level]) + ("." if level == 1 else "")
            teks_penuh = f"{nomor}\t{teks}"
        else:
            teks_penuh = teks
        p = self.doc.add_paragraph(style=f"Heading {level}")
        if bernomor:
            pf = p.paragraph_format
            pf.left_indent, pf.first_line_indent = Cm(1.5), Cm(-1.5)
            pf.tab_stops.add_tab_stop(Cm(1.5))
        self.runs(p, teks_penuh)
        self.daftar_judul.append((level, teks_penuh.replace("\t", " ")))
        return p

    def takarir(self, jenis, teks):
        """'Tabel: ...' / 'Gambar: ...' -> 'Tabel 1. ...' bernomor otomatis, rata tengah."""
        self.nomor_takarir[jenis] += 1
        p = self.para()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.keep_with_next = jenis == "Tabel"  # takarir tabel di atas tabel
        p.add_run(f"{jenis} {self.nomor_takarir[jenis]}. ").bold = True
        self.runs(p, teks)
        return p

    def gambar(self, path, lebar=None):
        f = Path(path) if Path(path).is_absolute() else self.basis / path
        p = self.para()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.keep_with_next = True  # takarir gambar di bawah gambar
        if not f.exists():  # draf: penanda yang terlihat, bukan build gagal
            print(f"PERINGATAN: gambar tidak ditemukan: {f}", file=sys.stderr)
            _arsir(p._p.get_or_add_pPr(), "F2F2F2")
            p.add_run(f"[GAMBAR: {path}]").italic = True
            return
        p.add_run().add_picture(str(f), width=Cm(min(float(lebar or self.lebar_teks), self.lebar_teks)))

    def kode(self, baris):
        """Blok kode/perintah: huruf monospasi, berarsir, rata kiri."""
        ukuran = Pt(max(8, float(self.cfg["ukuran"]) - 1.5))
        baris = baris or [""]
        for i, b in enumerate(baris):
            p = self.para()
            pf = p.paragraph_format
            pf.left_indent = Cm(0.3)
            pf.space_after = Pt(0) if i < len(baris) - 1 else Pt(6)
            pf.line_spacing = 1.0
            pf.keep_with_next = i < len(baris) - 1
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            _arsir(p._p.get_or_add_pPr(), "F2F2F2")
            r = p.add_run(b)
            r.font.name, r.font.size = FONT_KODE, ukuran
            _set_font(r._r, FONT_KODE)

    def daftar_isi(self):
        self.p_daftar_isi = self.para()

    def isi_daftar_isi(self):
        """Field TOC. Isi awal = daftar judul (tanpa nomor halaman) agar pratinjau tidak kosong;
        Word memperbarui isi + nomor halaman saat dibuka (updateFields)."""
        if self.p_daftar_isi is None:
            return
        awal = self.p_daftar_isi
        r = awal.add_run()
        for tag, teks in (("begin", None), (None, ' TOC \\o "1-3" \\h \\z \\u '), ("separate", None)):
            el = OxmlElement("w:fldChar" if tag else "w:instrText")
            if tag:
                el.set(qn("w:fldCharType"), tag)
            else:
                el.set(qn("xml:space"), "preserve")
                el.text = teks
            r._r.append(el)
        entri = [(lv, t) for lv, t in self.daftar_judul if lv <= 3] or [(1, "(belum ada judul)")]
        sebelumnya = awal
        for i, (lv, t) in enumerate(entri):
            p = awal if i == 0 else self._sisip_setelah(sebelumnya)
            p.paragraph_format.left_indent = Cm(0.6 * (lv - 1))
            p.paragraph_format.space_after = Pt(2)
            self.runs(p, t)
            sebelumnya = p
        el = OxmlElement("w:fldChar")
        el.set(qn("w:fldCharType"), "end")
        sebelumnya.add_run()._r.append(el)
        upd = OxmlElement("w:updateFields")
        upd.set(qn("w:val"), "true")
        self.doc.settings.element.append(upd)

    @staticmethod
    def _sisip_setelah(paragraf):
        from docx.text.paragraph import Paragraph
        baru = OxmlElement("w:p")
        paragraf._p.addnext(baru)
        return Paragraph(baru, paragraf._parent)

    # -- blok :::
    def blok_catatan(self, baris, args):
        """Kotak catatan/peringatan berarsir: '::: catatan PERHATIAN'."""
        self._tempel_ke_sebelumnya()
        t = self.doc.add_table(rows=1, cols=1)
        t.style = "Table Grid"
        _lebar_kolom(t, [self.lebar_teks])
        sel = t.cell(0, 0)
        _arsir(sel._tc.get_or_add_tcPr(), "F2F2F2")
        if args:
            self.para(sel).add_run(" ".join(args)).bold = True
        for b in baris:
            self.baris(b, sel).alignment = WD_ALIGN_PARAGRAPH.LEFT
        self._spasi_setelah_tabel()

    def blok_label(self, baris, args):
        lebar_label = float(args[0].replace(",", ".")) if args else 3.5
        lebar_titik = 0.5
        rows = []
        for b in baris:
            label, sep, isi = b.partition("|")
            if not sep:
                label, isi = "", label
            if isi.startswith(" "):
                isi = isi[1:]
            if label.strip() or not rows:
                rows.append((label.strip(), []))
            rows[-1][1].append(isi)
        t = self.doc.add_table(rows=len(rows), cols=3)
        _tanpa_garis(t)
        _lebar_kolom(t, [lebar_label, lebar_titik, self.lebar_teks - lebar_label - lebar_titik])
        for i, (label, isi) in enumerate(rows):
            sel = t.rows[i].cells
            self.runs(self.para(sel[0]), label).alignment = WD_ALIGN_PARAGRAPH.LEFT
            self.para(sel[1]).add_run(":" if label else "")
            for b in isi:
                self.baris(b, sel[2])
        self._spasi_setelah_tabel()

    def blok_ttd(self, baris, args):
        kanan = "kanan" in args
        rata = WD_ALIGN_PARAGRAPH.LEFT if "rata-kiri" in args else WD_ALIGN_PARAGRAPH.CENTER
        rows = [[c.strip() for c in b.split("|")] for b in baris]
        ncol = max(len(r) for r in rows)
        if kanan:
            rows = [[""] + r for r in rows]
            ncol += 1
        self._tempel_ke_sebelumnya()  # halaman tanda tangan memuat teks terakhir, bukan berdiri sendiri
        t = self.doc.add_table(rows=len(rows), cols=ncol)
        _tanpa_garis(t)
        _lebar_kolom(t, [self.lebar_teks / ncol] * ncol)
        for row in t.rows:  # blok tanda tangan tidak terpotong antarhalaman
            row._tr.get_or_add_trPr().insert(0, OxmlElement("w:cantSplit"))
        for i, r in enumerate(rows):
            for j in range(ncol):
                isi = r[j] if j < len(r) else ""
                sel = t.cell(i, j)
                p = self.para(sel)
                p.alignment = rata
                p.paragraph_format.space_after = Pt(0)
                p.paragraph_format.keep_with_next = True
                if isi == "[ttd]":
                    p.paragraph_format.space_before = Pt(54)
                elif isi == "[meterai]":
                    self._kotak_meterai(sel, p)
                else:
                    self.runs(p, isi)
        self._spasi_setelah_tabel()

    def _kotak_meterai(self, sel, p_awal):
        p_awal.paragraph_format.space_before = Pt(6)
        kotak = sel.add_table(rows=1, cols=1)
        kotak.style = "Table Grid"
        kotak.alignment = WD_TABLE_ALIGNMENT.CENTER
        _lebar_kolom(kotak, [2.6])
        kotak.rows[0].height = Cm(1.6)
        p = kotak.cell(0, 0).paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run("METERAI\nRp10.000")
        r.font.size = Pt(7)
        r.font.color.rgb = RGBColor(0x80, 0x80, 0x80)
        for p in sel.paragraphs[1:]:
            p.paragraph_format.space_after = Pt(0)

    def blok_tabel(self, baris, args):
        rows = [[c.strip() for c in b.strip().strip("|").split("|")] for b in baris
                if not re.fullmatch(r"[\s|:-]+", b)]
        ncol = max(len(r) for r in rows)
        rasio = [float(x) for x in args[0].split(",")] if args else [1] * ncol
        self._tempel_ke_sebelumnya()
        t = self.doc.add_table(rows=len(rows), cols=ncol)
        t.style = "Table Grid"
        _lebar_kolom(t, self._lebar_tabel(rows, rasio))
        utuh = len(rows) <= 15  # ponytail: tabel pendek dijaga satu halaman; tabel panjang boleh terpotong
        for i, row in enumerate(t.rows):
            trpr = row._tr.get_or_add_trPr()
            trpr.insert(0, OxmlElement("w:cantSplit"))
            if i == 0:
                trpr.append(OxmlElement("w:tblHeader"))  # kepala tabel diulang di halaman berikut
        for i, r in enumerate(rows):
            for j in range(ncol):
                p = self.para(t.cell(i, j))
                p.paragraph_format.space_after = Pt(0)
                p.paragraph_format.keep_with_next = utuh and i < len(rows) - 1
                self.runs(p, r[j] if j < len(r) else "")
                if i == 0:
                    _arsir(t.cell(i, j)._tc.get_or_add_tcPr(), "D9D9D9")
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    for run in p.runs:
                        run.bold = True
        self._spasi_setelah_tabel()

    def _lebar_tabel(self, rows, rasio):
        """Lebar kolom menurut rasio, tetapi tidak lebih sempit dari kata terpanjang di kolom itu
        (mencegah kata terpotong "Vers/i"). ponytail: lebar huruf diperkirakan, bukan diukur."""
        cm_per_huruf = float(self.cfg["ukuran"]) * 0.62 / 28.35
        minimum = []
        for j in range(len(rasio)):
            kata = [k for r in rows for k in re.split(r"\s+|<br>", re.sub(r"[*_`]", "", r[j] if j < len(r) else ""))]
            minimum.append(max((len(k) for k in kata), default=1) * cm_per_huruf + 0.35)
        if sum(minimum) >= self.lebar_teks:
            return [self.lebar_teks * m / sum(minimum) for m in minimum]
        tetap = {}
        while True:  # kolom di bawah minimum dikunci, sisa lebar dibagi ulang menurut rasio
            sisa = self.lebar_teks - sum(tetap.values())
            bebas = [j for j in range(len(rasio)) if j not in tetap]
            total = sum(rasio[j] for j in bebas)
            baru = {j: minimum[j] for j in bebas if sisa * rasio[j] / total < minimum[j]}
            if not baru:
                return [tetap.get(j, sisa * rasio[j] / total) for j in range(len(rasio))]
            tetap.update(baru)

    def _tempel_ke_sebelumnya(self):
        """keep_with_next pada paragraf sebelum blok (melewati paragraf spasi kosong)."""
        for el in reversed(list(self.doc.element.body.iterchildren())):
            if el.tag.endswith("}sectPr"):
                continue
            if not el.tag.endswith("}p"):
                break
            ppr = el.get_or_add_pPr()
            if ppr.find(qn("w:keepNext")) is None:
                ppr.insert(0, OxmlElement("w:keepNext"))
            if "".join(el.itertext()).strip():
                break

    def _spasi_setelah_tabel(self):
        self.doc.add_paragraph().paragraph_format.space_after = Pt(0)

    def kop(self, path):
        gambar = (self.basis / path) if not Path(path).is_absolute() else Path(path)
        p = self.para()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(0)
        p.add_run().add_picture(str(gambar), width=Cm(self.lebar_teks))


# ---------------------------------------------------------------- pengurai naskah

def baca_frontmatter(teks):
    cfg = {}
    if teks.startswith("---"):
        kepala, _, teks = teks[3:].partition("\n---")
        teks = teks.split("\n", 1)[1] if "\n" in teks else ""
        for b in kepala.splitlines():
            k, sep, v = b.partition(":")
            if sep:
                cfg[k.strip()] = v.strip()
    nama = cfg.get("profil", "kontrak")
    if nama not in PROFIL:
        raise SystemExit(f"profil '{nama}' tidak dikenal; pilih: {', '.join(PROFIL)}")
    return {**PROFIL[nama], **cfg}, teks


def bangun(teks, basis=Path(".")):
    cfg, isi = baca_frontmatter(teks)
    w = Penulis(cfg, basis)
    if cfg.get("kop"):
        w.kop(cfg["kop"])
    baris = isi.splitlines()
    i = 0
    while i < len(baris):
        b = baris[i].rstrip()
        i += 1
        polos = b.strip()
        if not polos or polos.startswith("%%"):
            continue
        if polos.startswith("```"):
            blok = []
            while i < len(baris) and not baris[i].strip().startswith("```"):
                blok.append(baris[i].rstrip())
                i += 1
            i += 1
            w.kode(blok)
            continue
        if polos.startswith(":::"):
            nama, *args = polos[3:].split()
            blok = []
            while i < len(baris) and baris[i].strip() != ":::":
                if baris[i].strip() and not baris[i].strip().startswith("%%"):
                    blok.append(baris[i].rstrip())
                i += 1
            i += 1
            getattr(w, f"blok_{nama}")(blok, args)
            continue
        m = re.fullmatch(r"\[\[(\S+)(?:\s+(.+?))?\]\]", polos)
        if m:
            perintah, arg = m.group(1), (m.group(2) or "").strip()
            n = int(arg) if arg.isdigit() else 1
            if perintah == "halaman-baru":
                w.para().add_run().add_break(WD_BREAK.PAGE)
            elif perintah == "spasi":
                for _ in range(n):
                    w.para()
            elif perintah == "daftar-isi":
                w.daftar_isi()
            elif perintah == "gambar":
                m2 = re.fullmatch(r"(.+?)(?:\s+([\d.]+))?", arg)
                w.gambar(m2.group(1), m2.group(2))
            elif perintah == "garis":
                p = w.para()
                p.paragraph_format.space_after = Pt(6)
                _garis_bawah(p, 18)
            else:
                raise ValueError(f"perintah tidak dikenal: {polos}")
            continue
        m = re.match(r"^(#{1,4})([.-])\s+(.*)$", polos)
        if m:
            w.judul_bernomor(m.group(3), len(m.group(1)), bernomor=m.group(2) == ".")
            continue
        m = re.match(r"^(Tabel|Gambar):\s+(.*)$", polos)
        if m:
            w.takarir(m.group(1), m.group(2))
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", polos)
        if m:
            w.judul(m.group(2), len(m.group(1)))
        elif polos.startswith("<> "):
            w.baris(polos[3:], rata=WD_ALIGN_PARAGRAPH.CENTER)
        elif polos.startswith("-> "):
            w.baris(polos[3:], rata=WD_ALIGN_PARAGRAPH.RIGHT)
        else:
            w.baris(b)
    w.isi_daftar_isi()
    return w.doc


def ke_pdf(docx_path: Path):
    soffice = shutil.which("soffice") or next(
        (p for p in (r"C:\Program Files\LibreOffice\program\soffice.exe",
                     "/Applications/LibreOffice.app/Contents/MacOS/soffice") if Path(p).exists()), None)
    if not soffice:
        print("LibreOffice tidak ditemukan; PDF dilewati.", file=sys.stderr)
        return None
    # Profil terpisah agar tidak bentrok dengan LibreOffice yang sedang terbuka.
    with tempfile.TemporaryDirectory() as profil:
        r = subprocess.run([soffice, f"-env:UserInstallation={Path(profil).as_uri()}", "--headless",
                            "--convert-to", "pdf", "--outdir", str(docx_path.parent.resolve()),
                            str(docx_path.resolve())], capture_output=True, text=True)
    if r.returncode:
        print(f"Konversi PDF gagal: {r.stderr or r.stdout}", file=sys.stderr)
        return None
    return docx_path.with_suffix(".pdf")


def main():
    ap = argparse.ArgumentParser(description="Naskah .md -> .docx dokumen formal Indonesia")
    ap.add_argument("naskah")
    ap.add_argument("-o", "--output")
    ap.add_argument("--pdf", action="store_true")
    a = ap.parse_args()
    src = Path(a.naskah)
    out = Path(a.output) if a.output else src.with_suffix(".docx")
    bangun(src.read_text(encoding="utf-8"), src.parent).save(out)
    print(f"OK  {out}")
    if a.pdf:
        pdf = ke_pdf(out)
        if pdf:
            print(f"OK  {pdf}")


if __name__ == "__main__":
    main()
