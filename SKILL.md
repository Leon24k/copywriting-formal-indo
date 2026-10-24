---
name: copywriting-formal-indo
description: >
  Menulis, menyunting, dan memeriksa dokumen formal berbahasa Indonesia (ragam baku, kalimat efektif)
  dan menghasilkannya sebagai Word (.docx). Cakupan: (1) dokumen teknis & korporat — kebijakan, SOP/prosedur
  gaya ISO dan perbankan, prosedur backup–restore, DRP/BCP, instruksi kerja, BRD/FSD/TSD/SRS, laporan;
  (2) naskah dinas — SK, peraturan internal, surat edaran, surat tugas, nota dinas, surat keterangan;
  (3) dokumen hukum — perjanjian, PKS, MoU, NDA, addendum, surat kuasa, PKWT, berita acara, somasi.
  Mengikuti EYD V, KBBI VI, Lampiran II UU 12/2011, ANRI 5/2021, POJK/PADK OJK, ISO 27001/22301, dengan
  pemeriksa otomatis (lint) untuk ejaan, gaya, terbilang, tanggal, penomoran, dan kaidah per jenis dokumen.
  Use when the user asks to write, rewrite, polish, review, or format any formal Indonesian document or
  narrative (technical documentation, banking/ISO procedures, specifications, official letters, contracts),
  including checking an existing .docx.
compatibility: >
  Any Agent Skills client (Claude Code, Codex, Antigravity, OpenCode, Cursor, Copilot, ZCode, Kiro, etc.).
  Needs Python 3.9+ with python-docx and shell access to run scripts/; LibreOffice optional for PDF preview.
---

# Copywriting Formal Indonesia → Word

Semua path relatif terhadap direktori skill ini. Python: `python` (Windows) atau `python3`.
Dependensi: `python-docx`. LibreOffice opsional, untuk pratinjau PDF.

## Alur kerja (wajib urut)

1. **Klasifikasi** dokumen, lalu baca file cabangnya (router). Jangan memuat semua referensi.
   **Selalu baca `references/gaya-formal.md`**: kaidah kalimat efektif dan istilah teknis berlaku
   untuk semua jenis dokumen.
2. Dokumen hukum: cek dulu apakah perbuatan itu **wajib akta notaris/PPAT**
   (`references/wajib-notaris-meterai.md`).
3. **Kumpulkan fakta** yang belum ada (lihat "Data minimum"). Tanyakan sekali dalam satu daftar.
   Yang tidak diketahui ditulis `[PLACEHOLDER]`. **Jangan mengarang** nomor dokumen, nomor
   peraturan, angka SLA/RTO/RPO, nama sistem, nomor akta, atau rantai perubahan peraturan.
4. **Salin template** `templates/<jenis>.md` sebagai titik awal, lalu tulis naskah lengkap dengan
   sintaks `references/format-naskah.md`. Hapus bagian yang tidak relevan dan nomori ulang;
   judul `#.` dinomori otomatis.
5. Angka dan tanggal:
   - tanggal pembukaan: `python scripts/terbilang.py tanggal YYYY-MM-DD` (hari dihitung, tidak ditebak);
   - uang: `python scripts/terbilang.py rp 150000000`.
6. **Lint**: `python scripts/lint.py naskah.md`.
   - Perbaiki semua GALAT.
   - Tinjau setiap PERINGATAN.
   - INFO berisi saran gaya, padanan istilah, dan sisa isian. Terapkan bila tidak mengubah makna teknis.
7. **Build**: `python scripts/build_docx.py naskah.md -o <nama>.docx --pdf`.
   - Lihat halaman PDF untuk memeriksa tata letak: daftar isi, tabel, blok tanda tangan, judul yatim.
   - Verifikasi akhir paling akurat di MS Word.
8. **Self-audit** (checklist di bawah), lalu serahkan file.
   - Ringkas apa yang perlu diisi atau diverifikasi pengguna.
   - Dokumen hukum: tutup dengan catatan bahwa dokumen adalah draf yang perlu ditinjau advokat/notaris.

**Menyunting teks atau `.docx` milik pengguna:**
1. Jalankan `python scripts/lint.py file.docx` dan baca isinya.
2. Laporkan temuan per bagian (kutip, lalu usulan perbaikan).
3. Jangan menulis ulang seluruh dokumen kecuali diminta.

**Hanya diminta memperbaiki narasi**, tanpa file: terapkan `references/gaya-formal.md`, lalu
tampilkan hasil plus daftar perubahan penting.

## Router

| Dokumen | Baca | Template | Profil |
|---|---|---|---|
| **Kebijakan** | `jenis/kebijakan-sop.md` | `kebijakan` | dokumen |
| **SOP/prosedur, instruksi kerja** (gaya ISO/perbankan/pemerintah) | `jenis/kebijakan-sop.md` | `sop` | dokumen |
| **Prosedur backup & restore** | `jenis/kebijakan-sop.md` §Backup | `prosedur-backup-restore` | dokumen |
| **DRP / BCP** | `jenis/kebijakan-sop.md` §DRP | `rencana-pemulihan-bencana` | dokumen |
| **BRD / FSD / TSD / SRS / dokumen desain** | `jenis/spesifikasi.md` | `brd`, `fsd`, `tsd` | dokumen |
| Laporan, kajian, memo internal, narasi formal lain | `references/gaya-formal.md` | `sop` (ambil kerangka kendali dokumen) | dokumen |
| SK pemerintah/PTN/BUMN | `jenis/keputusan-naskah-dinas.md` | `keputusan` | keputusan |
| SK direksi/yayasan/PTS | `jenis/keputusan-naskah-dinas.md` | `keputusan-direksi` | keputusan |
| Peraturan direksi/rektor | `jenis/keputusan-naskah-dinas.md` §peraturan | `peraturan-direksi` | keputusan |
| Surat edaran, surat tugas | `jenis/keputusan-naskah-dinas.md` §naskah lain | `surat-edaran`, `surat-tugas` | keputusan |
| Nota dinas, surat keterangan | `jenis/keputusan-naskah-dinas.md` §naskah lain | `nota-dinas`, `surat-keterangan` | surat |
| Perjanjian umum, PKS, jasa, jual beli B2B | `jenis/kontrak.md` | `perjanjian-kerja-sama` | kontrak |
| NDA / MoU / addendum | `jenis/kontrak.md` | `nda`, `nota-kesepahaman`, `addendum` | kontrak |
| Utang piutang, sewa rumah, jual beli kendaraan | `jenis/kontrak.md` §konsumen | `perjanjian-utang-piutang`, `perjanjian-sewa-rumah`, `perjanjian-jual-beli-kendaraan` | kontrak |
| Surat kuasa | `jenis/kuasa.md` | `surat-kuasa-khusus-litigasi`, `surat-kuasa-khusus-administratif` | kontrak |
| PKWT/PKWTT, surat peringatan | `jenis/ketenagakerjaan.md` | `pkwt`, `surat-peringatan` | kontrak / surat |
| Surat pernyataan, berita acara, somasi | `jenis/pernyataan-berita-acara-somasi.md` | `surat-pernyataan`, `berita-acara-serah-terima`, `somasi` | kontrak |
| Keputusan sirkuler, risalah RUPS, pendapat hukum | `jenis/korporasi.md` | `keputusan-sirkuler-pemegang-saham` | kontrak |

Referensi lintas jenis:
- `references/gaya-formal.md`: kalimat efektif, nominalisasi, istilah TI, kata modal. **Selalu dibaca.**
- `references/bahasa-hukum.md`: Lampiran II, angka, rujukan pasal, ejaan.
- `references/format-naskah.md`: sintaks naskah dan profil Word.
- `references/wajib-notaris-meterai.md`: hanya untuk dokumen hukum.

Jenis yang tidak ada di tabel: pakai struktur terdekat dan kaidah universal.

## Data minimum yang ditanyakan

- **Dokumen teknis/korporat**:
  - nama organisasi, nomor dokumen dan skema penomoran, versi, pemilik dokumen, klasifikasi;
  - siapa yang menyusun, memeriksa, dan menyetujui;
  - sistem/proses yang dicakup;
  - angka nyata (jadwal, retensi, RTO/RPO, SLA);
  - regulasi/standar yang wajib diacu;
  - gaya rumah pengguna (contoh dokumen lama bila ada).
- **Naskah dinas**: pedoman tata naskah instansi, kop/logo, format nomor, penanda tangan.
- **Dokumen hukum**:
  - identitas para pihak dan dasar kewenangan penanda tangan;
  - objek, nilai, jangka waktu, cara bayar;
  - forum sengketa (PN **atau** arbitrase);
  - tempat dan tanggal.

## Kaidah universal

1. **Ragam baku dan kalimat efektif** (`references/gaya-formal.md`):
   - satu gagasan per kalimat;
   - subjek dan predikat jelas;
   - verba langsung, bukan "melakukan + nominalisasi";
   - tanpa pleonasme;
   - tanpa "di mana"/"yang mana" sebagai kata penghubung.
2. **Konsistensi istilah.** Satu konsep satu istilah, ditulis sama di seluruh dokumen, termasuk
   label pihak, nama sistem, dan nama peran.
3. **Istilah asing — baku, bukan kaku**:
   - pakai istilah yang dipakai sehari-hari oleh pembaca (*backup*, *server*, *deploy*), dicetak *miring*;
   - padanan Indonesia hanya bila lazim (pengguna, kata sandi, unduh, berkas); jangan memaksakan padanan purist (rekam cadang, peladen, surel, galat, tembolok);
   - singkatan dan istilah yang mungkin asing bagi pembaca dijelaskan pada kemunculan pertama dan dimasukkan ke daftar istilah;
   - nama produk, merek, perintah, dan nama berkas **tidak** dimiringkan; kode memakai `` `kode` ``.
4. **Singkatan**: kepanjangan pada kemunculan pertama, lalu singkatan konsisten; cantumkan di tabel definisi.
5. **Kata modal normatif** (`references/gaya-formal.md` §3):
   - **spesifikasi dan SOP** (BSN PSN 08): **harus** / **tidak boleh** / **sebaiknya** / **boleh** (izin) / **dapat** (kemampuan);
   - "akan" bukan kebutuhan; "wajib" jangan dipakai di spesifikasi;
   - **peraturan, kebijakan, kontrak** (Lampiran II): **wajib** / **dilarang** / **dapat** / harus (syarat);
   - jangan memakai "dapat" untuk hal yang wajib.
6. **Angka**:
   - satuan baku: `10 GB`, `99,9%`, desimal koma, ribuan titik;
   - waktu `pukul 09.00 WIB`;
   - dokumen hukum: angka + huruf, `30 (tiga puluh) hari`.
   - SOP, spesifikasi, dan dokumen teknis: angka saja (`1 jam`, `30 hari`). Angka + huruf di sana terasa seperti kontrak.
7. **Rujukan internal memakai nomor** ("Bagian 6.1", "Tabel 2", "Pasal 5 ayat (2)"), bukan "di atas"/"tersebut".
8. **Satu sumber kebenaran.** Angka jadwal/SLA/frekuensi ditulis di satu tabel; bagian lain merujuk ke sana.
9. **Jangan mengarang regulasi/standar.**
   - Rujukan hanya dari referensi skill ini atau dari sumber pengguna. Selain itu tulis `[VERIFIKASI: ...]`.
   - Status yang sedang bergerak (UU Ketenagakerjaan baru, PP PDP, revisi ISO) disebut sebagai hal yang perlu dicek.
10. **Format Word mengikuti profil.** Pedoman/gaya rumah pengguna selalu menang.

## Checklist self-audit (sebelum diserahkan)

1. ☐ Lint bersih dari GALAT; setiap PERINGATAN sudah ditinjau.
2. ☐ Kalimat efektif:
   - tidak ada "melakukan pe-an" yang bisa jadi verba;
   - tidak ada pasif tanpa pelaku untuk langkah wajib;
   - tidak ada kalimat >35 kata yang bisa dipecah.
3. ☐ Istilah, label, dan singkatan konsisten; istilah asing dimiringkan; tidak ada padanan yang terasa dipaksakan.
4. ☐ Penomoran judul, tabel, dan gambar berurutan; semua rujukan "Tabel n/Bagian n/Pasal n" benar.
5. ☐ Angka, frekuensi, dan tenggat tidak saling bertentangan antarbagian.
6. ☐ Dokumen teknis/korporat:
   - kendali dokumen lengkap (nomor, versi, pemilik, klasifikasi, pengesahan 3 peran, riwayat perubahan, daftar isi);
   - langkah prosedur bernomor dengan pelaksana dan keluaran;
   - kebutuhan (FSD/SRS) ber-ID, terukur, dan dapat diuji.
7. ☐ SK: Menimbang "bahwa", urutan Mengingat, diktum KESATU, diktum terakhir klausul berlaku, nama tanpa gelar.
8. ☐ Kontrak:
   - komparisi dan kewenangan;
   - forum **satu**;
   - ada hukum yang berlaku;
   - keadaan kahar diatur;
   - denda berbatas;
   - Pasal 1266 dan 1267 dikesampingkan bersama;
   - dokumen wajib notaris diperingatkan.
9. ☐ Tidak ada `[PLACEHOLDER]` yang terlewat tanpa diberitahukan.
10. ☐ PDF pratinjau sudah dilihat.

## Belajar dari koreksi pengguna

Ketika pengguna mengoreksi ejaan, istilah, frasa, atau gaya yang bersifat **umum**:
1. Tambahkan baris ke `data/kustom.tsv` dengan format `salah<TAB>benar<TAB>kategori<TAB>catatan`.
   Kategori `gaya` dilaporkan sebagai INFO; selain itu PERINGATAN. Lint langsung memakainya.
2. Preferensi yang bukan kata dicatat di **Preferensi pengguna** di bawah. Contoh: "di kantor kami
   backup tetap ditulis *backup*", "pakai gaya perintah untuk langkah SOP", "font Calibri 11".
3. Beri tahu pengguna apa yang dicatat.

Setiap aturan baru terlihat dan dapat dihapus.

### Preferensi pengguna

<!-- Agent menambahkan preferensi di sini, satu baris per preferensi, dengan tanggal. -->

## Jebakan

- **Perbankan**: SEOJK 21/2017 **dicabut 1 Maret 2026**. Yang dirujuk sekarang POJK 11/POJK.03/2022 +
  PADK OJK 1/2026 + SEOJK 29/SEOJK.03/2022. BPR: POJK 34/2025 berlaku 18 Desember 2026.
- Jangan mengutip Permenpan RB 80/2012 (dicabut), PP 44/1994 (sewa, dicabut), PMK 134/2021 (meterai, diganti PMK 78/2024).
- UU 12/2011 terakhir diubah UU 1/2026. Rantai perubahan peraturan lain juga bisa berubah, jadi verifikasi.
- F4 = 210 × 330 mm (ANRI 5/2021). Bila instansi memakai 215 × 330, set `kertas: 21.5x33`.
- Daftar isi dan nomor halaman adalah field Word. Saat membuka, setujui dialog pembaruan field, atau tekan F9.
- Nomor butir ditulis sebagai teks (stabil saat disunting pihak lain); judul `#.` dinomori builder.
