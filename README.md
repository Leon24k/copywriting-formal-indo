# copywriting-formal-indo

Skill Claude Code untuk **menulis, menyunting, dan memeriksa dokumen formal berbahasa Indonesia**
(ragam baku, kalimat efektif) dan menghasilkannya sebagai **Word (.docx)**.

| Domain | Contoh dokumen |
|---|---|
| Teknis & korporat | kebijakan, SOP/prosedur gaya ISO dan perbankan, prosedur backup–restore, DRP/BCP, BRD, FSD/SRS/SKPL, TSD/SDD/DPPL, laporan |
| Naskah dinas | SK, peraturan direksi/rektor, surat edaran, surat tugas, nota dinas, surat keterangan |
| Hukum | perjanjian, PKS, MoU, NDA, addendum, surat kuasa, PKWT, surat peringatan, berita acara, somasi, keputusan sirkuler |

Acuan: EYD V, KBBI VI, PASTI Badan Bahasa, BSN PSN 08, ISO/IEC/IEEE 29148, ISO/IEC 27001:2022,
ISO 22301, POJK 11/POJK.03/2022, PADK OJK 1/2026, SEOJK 29/2022, Lampiran II UU 12/2011,
ANRI 5/2021, dan KUHPerdata. Riset dilakukan per 24 Oktober 2026.

Kerangka awal diilhami [claude-skill-indonesian-latex](https://github.com/dasarpemrograman/claude-skill-indonesian-latex)
(router per jenis dokumen, daftar kata terlarang, checklist audit). Isinya ditulis ulang dan diperluas.

## Isi

```
SKILL.md                       router, alur kerja, kaidah universal, checklist, belajar dari koreksi
jenis/
  kebijakan-sop.md             kebijakan, SOP, backup-restore, DRP/BCP, kendali dokumen (OJK, ISO)
  spesifikasi.md               BRD, FSD/SRS/SKPL, TSD/SDD/DPPL, cara menulis kebutuhan
  keputusan-naskah-dinas.md    SK, peraturan internal, surat edaran, surat tugas, nota dinas
  kontrak.md · kuasa.md · ketenagakerjaan.md · pernyataan-berita-acara-somasi.md · korporasi.md
references/
  gaya-formal.md               kalimat efektif, nominalisasi, kata modal, padanan istilah TI, notasi EYD
  bahasa-hukum.md              Lampiran II UU 12/2011, angka, rujukan pasal
  wajib-notaris-meterai.md     akta notaris/PPAT, meterai, saksi, tanda tangan elektronik
  format-naskah.md             sintaks naskah -> Word, profil kertas/huruf/margin
templates/                     29 kerangka siap isi
data/kata.tsv                  181 aturan ejaan/gaya/kaidah yang dibaca mesin
data/kustom.tsv                koreksi yang dipelajari dari pengguna
scripts/
  build_docx.py                naskah -> .docx (+ PDF pratinjau via LibreOffice)
  lint.py                      pemeriksa .md / .docx
  terbilang.py                 angka/rupiah/tanggal -> huruf, hari dihitung
tests/test_skill.py
```

## Fitur Word

- Profil `dokumen` (A4, Arial 11), `kontrak`, `keputusan` (F4, Bookman), dan `surat`.
- Judul bernomor otomatis 1 / 1.1 / 1.1.1 memakai gaya Heading Word, dengan **daftar isi otomatis**.
- Kepala halaman berisi nomor, judul, dan versi dokumen, plus **label klasifikasi**.
  Kaki halaman "Halaman x dari y".
- Tabel berkepala arsir dengan takarir **Tabel n.** dan **Gambar n.** otomatis.
  Lebar kolom tidak memotong kata.
- Blok perintah/kode monospasi berarsir, kotak catatan/PERHATIAN, sisip gambar.
- Untuk dokumen hukum: pasal/ayat/huruf dengan indentasi gantung, kotak paraf di setiap halaman,
  kotak meterai, dan blok tanda tangan yang tidak terpisah dari teks terakhir.
- Hasil diverifikasi dengan render **MS Word** dan LibreOffice.

## Pemeriksa otomatis (lint)

| Kode | Memeriksa |
|---|---|
| KATA | ejaan (KBBI VI/EYD V), nominalisasi ("melakukan pengecekan"), kalke, pleonasme, istilah asing tanpa miring, "di akses", "mengupdate", "pukul 09:00", meterai, Rp |
| SPEK | ID kebutuhan ganda atau dua skema, "akan" sebagai pengganti "harus", kata tidak terukur (cepat, mudah, tidak pernah), kebutuhan tanpa kata modal |
| TERBILANG | angka tidak cocok dengan huruf |
| HARI | nama hari tidak cocok dengan tanggal |
| PASAL | pasal/ayat loncat; rujukan ke pasal yang tidak ada |
| ISTILAH | istilah definisi tidak konsisten |
| SK | Menimbang, urutan hierarki dan kronologi Mengingat, diktum KESATU, klausul berlaku |
| KONTRAK | forum ganda atau tidak ada, hukum yang berlaku, denda tanpa batas, keadaan kahar, 1266 tanpa 1267 |
| ISIAN | sisa placeholder |

Aturan diturunkan dari pembedahan dokumen nyata:
- 8 perjanjian;
- 6 SK;
- 6 SOP/kebijakan (Pemkot Surakarta, universitas, Diskominfo Batam, Telkom, Bank Ina);
- 5 SKPL/DPPL.

Rinciannya ada di file `jenis/`.

## Pemasangan

```bash
git clone <repo-privat> ~/.claude/skills/copywriting-formal-indo
python -m pip install -r ~/.claude/skills/copywriting-formal-indo/requirements.txt
```

Pemakaian di Claude Code cukup dengan bahasa biasa. Contoh:
- "buatkan SOP backup restore untuk core banking"
- "rapikan narasi FSD ini biar formal"
- "buat SK pembentukan tim"
- "periksa kontrak ini" (lampirkan .docx)

## Pemakaian manual

```bash
python scripts/lint.py naskah.md            # atau dokumen.docx
python scripts/build_docx.py naskah.md --pdf
python scripts/terbilang.py tanggal 2026-10-24
python tests/test_skill.py
```

## Batasan

- **Status yang bergerak:**
  - UU Ketenagakerjaan baru (Putusan MK 168/PUU-XXI/2023);
  - PP 33/2026 tentang PDP;
  - ISO 9001:2026 yang masih dalam masa transisi;
  - POJK 34/2025 untuk BPR, berlaku 18 Desember 2026.
- **Belum terverifikasi:** status KBBI sebagian padanan istilah TI. Padanannya diambil dari PASTI Badan Bahasa.
- **Hasil adalah draf.** Dokumen hukum perlu ditinjau advokat/notaris. Dokumen kepatuhan perlu dicocokkan dengan kebijakan internal dan regulator.
