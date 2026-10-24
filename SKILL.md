---
name: dokumen-hukum-indonesia
description: >
  Menyusun, memeriksa, dan merapikan dokumen hukum/formal berbahasa Indonesia sebagai file Word (.docx):
  perjanjian/kontrak, PKS, MoU, NDA, addendum, surat kuasa, surat keputusan (SK), peraturan direksi,
  surat edaran, surat tugas, nota dinas, surat keterangan, surat pernyataan, berita acara, somasi,
  PKWT, surat peringatan, keputusan sirkuler pemegang saham, utang piutang, sewa, jual beli kendaraan.
  Mengikuti KUHPerdata, Lampiran II UU 12/2011, ANRI 5/2021, EYD V, dan KBBI VI, dengan pemeriksa
  otomatis (lint) untuk ejaan, terbilang, hari-tanggal, penomoran pasal, dan kaidah SK.
  Use when the user asks to draft, review, fix, or format any Indonesian legal/formal document,
  or asks to check an existing .docx contract/SK/letter.
---

# Dokumen Hukum Indonesia → Word

Semua path di bawah relatif terhadap direktori skill ini. Python: `python` (Windows) atau `python3`.
Dependensi: `python-docx`. LibreOffice opsional, untuk pratinjau PDF.

## Alur kerja (wajib urut)

1. **Klasifikasi** dokumen, lalu baca file cabangnya (tabel router). Jangan memuat semua referensi.
2. **Cek dulu apakah dokumen wajib akta notaris/PPAT** (`references/wajib-notaris-meterai.md`).
   Jika wajib, katakan sejak awal dan tawarkan draf/PPJB/kuasa saja.
3. **Kumpulkan fakta** yang belum ada (lihat "Data minimum"). Tanyakan sekali dalam satu daftar.
   Yang tidak diketahui ditulis `[PLACEHOLDER]`. **Jangan mengarang** nomor akta, NIK, nomor
   SK AHU, nomor Lembaran Negara, atau rantai perubahan peraturan.
4. **Salin template** `templates/<jenis>.md` sebagai titik awal, lalu tulis naskah lengkap dengan
   sintaks `references/format-naskah.md`. Hapus pasal yang tidak relevan dan **nomori ulang**.
5. **Tanggal pembukaan**: `python scripts/terbilang.py tanggal YYYY-MM-DD` (hari dihitung, tidak ditebak).
   Uang: `python scripts/terbilang.py rp 150000000`.
6. **Lint**: `python scripts/lint.py naskah.md`.
   - Perbaiki semua GALAT.
   - Tinjau PERINGATAN satu per satu; jelaskan ke pengguna bila sengaja dipertahankan.
   - INFO berisi saran gaya dan sisa isian.
7. **Build**: `python scripts/build_docx.py naskah.md -o <nama>.docx --pdf`.
   - Bila PDF dibuat, **lihat halaman PDF-nya** untuk memeriksa tata letak.
   - Yang dicek: blok tanda tangan tidak terpotong, tabel rapi, judul pasal tidak yatim di bawah halaman.
8. **Self-audit**: jalankan checklist di bawah, lalu serahkan file.
   - Ringkas: apa yang perlu diisi pengguna, keputusan yang diambil, dan risiko hukum yang perlu ditinjau.
   - **Selalu tutup dengan catatan bahwa dokumen adalah draf yang perlu ditinjau advokat/notaris
     sebelum ditandatangani.**

**Memeriksa `.docx` milik pengguna:**
- Jalankan `python scripts/lint.py file.docx`, lalu baca isinya.
- Laporkan temuan per pasal dengan usulan perbaikan.
- Jangan menulis ulang dokumen kecuali diminta.

## Router

| Dokumen | Baca | Template | Profil |
|---|---|---|---|
| Perjanjian umum, PKS, jasa, jual beli B2B | `jenis/kontrak.md` | `perjanjian-kerja-sama` | kontrak |
| NDA | `jenis/kontrak.md` §NDA | `nda` | kontrak |
| MoU / Nota Kesepahaman / Kesepakatan Bersama | `jenis/kontrak.md` §MoU | `nota-kesepahaman` | kontrak |
| Addendum / amandemen | `jenis/kontrak.md` §Addendum | `addendum` | kontrak |
| Utang piutang, sewa rumah, jual beli kendaraan | `jenis/kontrak.md` §konsumen | `perjanjian-utang-piutang`, `perjanjian-sewa-rumah`, `perjanjian-jual-beli-kendaraan` | kontrak |
| Surat kuasa (litigasi, administratif, direksi) | `jenis/kuasa.md` | `surat-kuasa-khusus-litigasi`, `surat-kuasa-khusus-administratif` | kontrak |
| SK pemerintah/PTN/BUMN | `jenis/keputusan-naskah-dinas.md` | `keputusan` | keputusan |
| SK direksi/yayasan/PTS | `jenis/keputusan-naskah-dinas.md` | `keputusan-direksi` | keputusan |
| Peraturan direksi/rektor | `jenis/keputusan-naskah-dinas.md` §peraturan | `peraturan-direksi` | keputusan |
| Surat edaran, surat tugas | `jenis/keputusan-naskah-dinas.md` §naskah lain | `surat-edaran`, `surat-tugas` | keputusan |
| Nota dinas, surat keterangan | `jenis/keputusan-naskah-dinas.md` §naskah lain | `nota-dinas`, `surat-keterangan` | surat |
| PKWT/PKWTT, surat peringatan | `jenis/ketenagakerjaan.md` | `pkwt`, `surat-peringatan` | kontrak / surat |
| Surat pernyataan, berita acara, somasi | `jenis/pernyataan-berita-acara-somasi.md` | `surat-pernyataan`, `berita-acara-serah-terima`, `somasi` | kontrak |
| Keputusan sirkuler, risalah RUPS, pendapat hukum | `jenis/korporasi.md` | `keputusan-sirkuler-pemegang-saham` | kontrak |

Selalu relevan:
- `references/bahasa-hukum.md`: pilihan kata, angka, rujukan, ejaan;
- `references/format-naskah.md`: sintaks naskah dan profil Word.

Jenis yang tidak ada di tabel: pakai struktur terdekat dan kaidah universal.

## Data minimum yang ditanyakan

- **Para pihak**:
  - perorangan: nama, NIK, tempat/tanggal lahir, pekerjaan, alamat;
  - badan hukum: nama PT, kedudukan, akta pendirian dan perubahan terakhir, SK AHU,
    **siapa penanda tangan dan dasar kewenangannya** (pasal anggaran dasar, persetujuan komisaris/RUPS, surat kuasa direksi).
- Objek, nilai (angka), jangka waktu (tanggal mulai dan akhir), cara bayar.
- Pilihan forum sengketa (PN mana **atau** arbitrase), tempat dan tanggal tanda tangan.
- Pemerintah/instansi: pedoman tata naskah instansi, kop/logo, format penomoran.

## Kaidah universal

1. **Bahasa Indonesia selalu ada.**
   - Dwibahasa: dua kolom dengan klausul versi yang berlaku (UU 24/2009 Pasal 31; SEMA 3/2023).
2. **Konsistensi istilah.**
   - Label pihak dan istilah definisi ditulis persis sama di seluruh naskah, termasuk blok tanda tangan.
   - Jangan mencampur PIHAK PERTAMA dan PIHAK KESATU.
3. **Angka + huruf** untuk jumlah, jangka waktu, dan uang: `30 (tiga puluh) hari`, `Rp5.000.000,00 (lima juta rupiah)`.
4. **Rujukan internal** memakai nomor: `sebagaimana dimaksud dalam Pasal 5 ayat (2)`.
   - Setelah menghapus atau menyisipkan pasal, periksa semua rujukan.
5. **Rincian**: `a. ...; b. ...; dan c. ....`, dengan "dan"/"atau" hanya sebelum butir terakhir.
6. **Kata kerja normatif**: wajib (kewajiban), harus (syarat), dapat (diskresi), dilarang (larangan), berhak (hak).
7. **Meterai Rp10.000** ("bermeterai cukup").
   - Meterai bukan syarat sah.
   - Satu meterai per asli yang ditandatangani, pada tanda tangan pihak yang menerima salinan lawan.
8. **Kewenangan penanda tangan** selalu dijelaskan di komparisi. Badan hukum tanpa dasar kewenangan adalah cacat paling umum.
9. **Jangan mengarang hukum.**
   - Nomor pasal, putusan, dan rantai perubahan peraturan hanya dari referensi skill ini atau dari sumber yang diberikan pengguna.
   - Selain itu tulis `[VERIFIKASI: ...]`.
   - Status hukum yang sedang bergerak (UU Ketenagakerjaan baru, peraturan pelaksana) harus disebut sebagai hal yang perlu dicek.
10. **Format Word mengikuti profil**; pedoman tata naskah instansi pengguna selalu menang.

## Checklist self-audit (sebelum diserahkan)

1. ☐ Lint bersih dari GALAT; setiap PERINGATAN sudah ditinjau.
2. ☐ Hari dan tanggal pembukaan cocok (dari `terbilang.py`), dan tanggal mulai/akhir cocok dengan lamanya jangka waktu.
3. ☐ Komparisi lengkap dengan dasar kewenangan; label pihak konsisten sampai ke blok tanda tangan.
4. ☐ Pasal dan ayat berurutan; semua rujukan internal menunjuk pasal yang benar.
5. ☐ Angka dan terbilang cocok; tidak ada isian `[...]` yang terlewat tanpa diberitahukan.
6. ☐ Kontrak:
   - forum sengketa **satu**;
   - ada hukum yang berlaku;
   - keadaan kahar didefinisikan;
   - denda punya batas;
   - Pasal 1266 **dan** 1267 dikesampingkan bila ada pengakhiran sepihak;
   - tenggat pemberitahuan tidak bertentangan antarpasal.
7. ☐ SK:
   - Menimbang diawali "bahwa" dan ditutup rumus "bahwa berdasarkan pertimbangan ...";
   - Mengingat urut hierarki lalu kronologis, dengan LN/TLN;
   - diktum KESATU dst.;
   - diktum terakhir adalah klausul berlaku;
   - nama penanda tangan tanpa gelar;
   - tembusan tanpa "Yth.".
8. ☐ Tidak ada klausul terlarang:
   - klausula baku B2C (Pasal 18 UU 8/1999);
   - masa percobaan di PKWT;
   - kuasa mutlak tanah;
   - kuasa mengosongkan paksa.
9. ☐ Dokumen wajib notaris/PPAT sudah diperingatkan.
10. ☐ PDF pratinjau sudah dilihat: tanda tangan tidak terpotong, kotak paraf muncul, nomor halaman benar.

## Belajar dari koreksi pengguna

Ketika pengguna mengoreksi ejaan, frasa, atau gaya yang bersifat **umum** (bukan khusus satu dokumen):
1. Tambahkan baris ke `data/kustom.tsv` dengan format `salah<TAB>benar<TAB>kategori<TAB>catatan`.
   Lint langsung memakainya.
2. Preferensi gaya yang bukan kata, misalnya "kantor kami selalu pakai PIHAK KESATU" atau
   "font Arial 11", dicatat di bagian **Preferensi pengguna** di bawah ini.
3. Beri tahu pengguna apa yang dicatat.

Tidak ada pembelajaran otomatis yang diam-diam. Setiap aturan baru terlihat dan dapat dihapus.

### Preferensi pengguna

<!-- Claude menambahkan preferensi di sini, satu baris per preferensi, dengan tanggal. -->

## Jebakan

- **F4 = 210 × 330 mm** menurut ANRI 5/2021. Beberapa instansi memakai 215 × 330; ganti dengan `kertas: 21.5x33`.
- PKS dengan pemda memakai label **PIHAK KESATU** (Permendagri 22/2020). Kontrak komersial lazim memakai PIHAK PERTAMA.
- Jangan mengutip **Permenpan RB 80/2012** (dicabut 2017), **PP 44/1994** (sewa, dicabut), atau **PMK 134/2021** (meterai, diganti PMK 78/2024).
- **UU 12/2011** terakhir diubah dengan **UU 1/2026**. Rantai perubahan peraturan lain juga bisa berubah, jadi verifikasi.
- Akta di bawah tangan **tidak eksekutorial** dan **tidak dapat** melahirkan fidusia/hak tanggungan.
- Nomor butir ditulis sebagai teks, bukan penomoran otomatis Word. Ini disengaja supaya stabil saat
  disunting pihak lain, tetapi penomoran ulang harus dilakukan manual.
