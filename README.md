# dokumen-hukum-indonesia

Skill Claude Code untuk menyusun dan memeriksa **dokumen hukum/formal berbahasa Indonesia**
dalam bentuk **Word (.docx)**. Cakupannya: perjanjian, PKS, MoU, NDA, addendum, surat kuasa, SK,
peraturan direksi, naskah dinas, PKWT, surat peringatan, berita acara, somasi, dan keputusan
sirkuler. Dokumen mengikuti KUHPerdata, Lampiran II UU 12/2011, ANRI 5/2021, EYD V, dan KBBI VI.

Kerangka awal diilhami [claude-skill-indonesian-latex](https://github.com/dasarpemrograman/claude-skill-indonesian-latex)
(router per jenis dokumen, daftar kata terlarang, checklist audit). Isinya ditulis ulang dan
diperluas untuk dokumen legal.

## Isi

```
SKILL.md                      router, alur kerja, kaidah universal, checklist, belajar dari koreksi
jenis/                        aturan per keluarga dokumen (dasar hukum, struktur, cacat umum)
  kontrak.md                  perjanjian, PKS, MoU, NDA, addendum, utang piutang, sewa, jual beli
  keputusan-naskah-dinas.md   SK, peraturan internal, surat edaran, surat tugas, nota dinas
  kuasa.md                    surat kuasa khusus/litigasi/administratif/direksi
  ketenagakerjaan.md          PKWT/PKWTT, surat peringatan, peraturan perusahaan
  pernyataan-berita-acara-somasi.md
  korporasi.md                keputusan sirkuler, risalah RUPS, pendapat hukum
references/
  bahasa-hukum.md             pilihan kata, angka, rujukan, ejaan (Lampiran II, EYD V, KBBI VI)
  wajib-notaris-meterai.md    akta notaris/PPAT, meterai, saksi, tanda tangan elektronik, bahasa
  format-naskah.md            sintaks naskah -> Word, profil kertas/huruf/margin
templates/                    26 kerangka siap isi (sintaks naskah)
data/kata.tsv                 ~165 aturan ejaan/kaidah yang dibaca mesin (terverifikasi KBBI VI)
data/kustom.tsv               koreksi yang dipelajari dari pengguna
scripts/
  build_docx.py               naskah .md -> .docx (+ PDF pratinjau via LibreOffice)
  lint.py                     pemeriksa .md / .docx
  terbilang.py                angka/rupiah/tanggal -> huruf, hari dihitung
tests/test_skill.py           uji: terbilang, lint, build semua template
```

## Pemasangan

```bash
git clone <repo-privat> ~/.claude/skills/dokumen-hukum-indonesia
python -m pip install -r ~/.claude/skills/dokumen-hukum-indonesia/requirements.txt
# opsional untuk pratinjau PDF: LibreOffice
```

Pemakaian di Claude Code cukup dengan bahasa biasa. Contoh: "buatkan PKS antara PT A dan
Universitas B tentang magang", "periksa kontrak ini (lampirkan .docx)", "buat SK pembentukan
panitia".

## Pemakaian manual

```bash
python scripts/terbilang.py tanggal 2026-10-24   # Sabtu, tanggal 24 (dua puluh empat) bulan Oktober ...
python scripts/terbilang.py rp 150000000         # Rp150.000.000,00 (seratus lima puluh juta rupiah)
python scripts/lint.py naskah.md                 # atau dokumen.docx
python scripts/build_docx.py naskah.md --pdf
python tests/test_skill.py
```

## Pemeriksa otomatis (lint)

| Kode | Memeriksa |
|---|---|
| KATA | bentuk tidak baku dan kaidah naskah: meterai, ditandatangani, Rp10.000,00, Yth., "dalam Pasal / pada ayat", "huruf a dan huruf b", "paling lambat" |
| TERBILANG | angka tidak cocok dengan huruf: `5.000.000 (lima ratus ribu)` |
| HARI | nama hari tidak cocok dengan tanggal |
| PASAL | pasal/ayat loncat atau ganda; rujukan ke pasal yang tidak ada |
| ISTILAH | istilah definisi ditulis tidak konsisten ("pihak pertama" vs "PIHAK PERTAMA") |
| SK | Menimbang tanpa "bahwa", urutan hierarki dan kronologi Mengingat, diktum KESATU..., klausul berlaku di diktum terakhir |
| KONTRAK | forum sengketa ganda atau tidak ada, hukum yang berlaku, denda tanpa batas, keadaan kahar tanpa pasal, 1266 tanpa 1267, BANI tidak jelas |
| ISIAN | sisa placeholder |

Aturan lint diturunkan dari pembedahan 8 perjanjian nyata (Permendagri, LKPP, universitas, BUMN,
swasta) dan 6 SK nyata (provinsi, kabupaten, KPU, UIN, BUMN, yayasan). Rinciannya ada di
`jenis/kontrak.md` dan `jenis/keputusan-naskah-dinas.md`.

## Perbedaan dengan repo acuan

| Repo acuan (LaTeX) | Skill ini |
|---|---|
| Output LaTeX | Output **.docx** (python-docx). Diuji di MS Word dan LibreOffice: F4/A4, indentasi gantung, paraf tiap halaman, kotak meterai, "Halaman x dari y", blok tanda tangan tidak terpisah dari teks |
| Fokus akademik + surat | Fokus **dokumen hukum**: 26 template, dasar hukum per jenis, daftar wajib notaris/PPAT |
| Daftar kata berisi kesalahan (otentik dianggap baku, "tak"/"besok" dianggap salah) | Diverifikasi ke KBBI VI daring (2026-10-24) |
| "Self-improving loop" yang tidak benar-benar menerapkan apa pun | Koreksi pengguna dicatat terbuka di `data/kustom.tsv` dan langsung dipakai lint |
| Pemeriksa KBBI daring yang rapuh (regex salah) | Lint luring dengan pemeriksaan struktural (terbilang, hari, pasal, SK, kontrak) dan uji otomatis |

## Status verifikasi dan batasan

- Rujukan hukum dikumpulkan dan diverifikasi per **24 Oktober 2026** dari sumber primer
  (peraturan.go.id, JDIH, putusan MA, ejaan.kemendikdasmen.go.id, kbbi.kemendikdasmen.go.id).
  Yang belum terverifikasi ditandai di file `jenis/`.
- Bagian yang sedang bergerak:
  - **UU Ketenagakerjaan baru** (Putusan MK 168/PUU-XXI/2023; target sekitar Oktober 2026);
  - teks butir Lampiran II yang diubah UU 13/2022;
  - rantai perubahan peraturan (mis. UU 12/2011 terakhir diubah UU 1/2026).
- Dokumen yang dihasilkan adalah **draf** dan perlu ditinjau advokat/notaris sebelum ditandatangani.
