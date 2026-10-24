# Format Naskah → .docx

`scripts/build_docx.py` mengubah naskah teks ini menjadi Word. **Satu baris = satu
paragraf.** Baris kosong diabaikan (jarak antarparagraf diatur profil).

## Frontmatter (opsional)

```
---
profil: kontrak          # kontrak | keputusan | surat | dokumen  (lihat tabel di bawah)
kertas: A4               # A4 (21 x 29,7) | F4 (21 x 33)
font: Bookman Old Style
ukuran: 12
spasi: 1.15              # spasi baris
jarak: 6                 # jarak setelah paragraf (pt)
margin: 2.5 2.5 2.5 3    # atas kanan bawah kiri (cm)
nomor_halaman: halaman   # halaman ("Halaman 1 dari 5") | strip ("- 2 -" di atas) | angka | tidak
paraf: PIHAK PERTAMA, PIHAK KEDUA   # kotak paraf di kaki setiap halaman
kop: kop.png             # gambar kop surat selebar teks (path relatif terhadap naskah)
indentasi_awal: 1.25     # indentasi baris pertama paragraf biasa (cm), default 0
kepala: SOP-TI-012 | Prosedur ... | Versi 1.0   # teks kepala halaman (dokumen teknis)
klasifikasi: Internal    # label klasifikasi di kanan kepala halaman (Rahasia/Internal/Publik)
judul: ...               # metadata Word (default: baris # pertama)
penulis: ...
---
```

| Profil | Kertas | Font | Spasi | Margin (a-ka-b-ki) | Nomor halaman | Untuk |
|---|---|---|---|---|---|---|
| `kontrak` | A4 | Bookman Old Style 12 | 1,15 | 2,5-2,5-2,5-3 | Halaman x dari y | perjanjian, PKS, NDA, kuasa, PKWT, BA, pernyataan |
| `keputusan` | F4 | Bookman Old Style 12 | 1,0 | 2-2-2,5-3 | - 2 - (atas tengah, hal. 1 tanpa nomor) | naskah **arahan**: keputusan, peraturan, surat edaran, surat tugas/perintah |
| `surat` | A4 | Arial 12 | 1,0 | 2-2-2,5-3 | - 2 - | naskah **korespondensi/khusus**: surat dinas, nota dinas, undangan, surat keterangan, somasi, SP |
| `dokumen` | A4 | Arial 11 | 1,15 | 2,5 semua sisi | Halaman x dari y | dokumen **teknis/korporat**: kebijakan, SOP, prosedur backup–restore, DRP, BRD/FSD/TSD, laporan |

Dasar: ANRI 5/2021 Pasal 68–69 (kertas), 76 (huruf), 78 (margin); Lampiran II UU 12/2011
butir 284 (Bookman Old Style 12, F4); Permendagri 1/2023 Pasal 35 (nomor halaman tengah atas).
Pemda: keputusan kepala daerah mengikuti Permendagri 80/2015 jo. 120/2018 (F4).
Kontrak dan dokumen korporat tidak punya standar resmi; profil `kontrak`/`dokumen` adalah praktik umum.
Kunci frontmatter menimpa profil. **Pedoman tata naskah instansi pengguna selalu didahulukan.**

## Baris

| Tulis | Hasil |
|---|---|
| `# JUDUL` | tengah, tebal, +2 pt |
| `## NOMOR: ...` | tengah, tebal |
| `### Pasal 1` / `### JUDUL PASAL` | tengah, tebal, menempel ke paragraf berikutnya |
| `#### Judul kiri` | kiri, tebal, menempel |
| `<> teks` | rata tengah |
| `-> teks` | rata kanan (mis. tempat, tanggal surat) |
| teks biasa | rata kiri-kanan |
| `(1) teks` · `a. teks` · `1. teks` · `1) teks` · `a) teks` · `- teks` | butir dengan **indentasi gantung** |
| awali dengan 4 spasi (atau 1 tab) per tingkat | butir bersarang / paragraf lanjutan sejajar teks butir di atasnya |
| `**tebal**` · `*miring*` · `__garis bawah__` | format sebaris |
| `%% catatan` | komentar, tidak dicetak |
| `[[halaman-baru]]` · `[[spasi]]` · `[[spasi 3]]` · `[[garis]]` | pemisah halaman, baris kosong, garis bawah kop |
| `#. Judul` · `##. Subjudul` · `###.` · `####.` | **judul bernomor otomatis** 1. / 1.1 / 1.1.1 (gaya Heading Word, masuk daftar isi) — dokumen teknis |
| `#- Judul` · `##- ...` | judul gaya Heading tanpa nomor (mis. Lampiran, Glosarium) |
| `[[daftar-isi]]` | daftar isi otomatis (Word memperbarui nomor halaman saat dibuka; setujui dialog "update fields") |
| `Tabel: judul` (sebelum `::: tabel`) | takarir **Tabel 1.** bernomor otomatis, di atas tabel |
| `[[gambar diagram.png]]` · `[[gambar diagram.png 12]]` lalu `Gambar: judul` | gambar rata tengah (lebar cm opsional) + takarir **Gambar 1.** di bawahnya |
| blok berpagar ```` ``` ```` | perintah/kode: huruf monospasi, berarsir, tidak diperiksa lint |
| `` `nama_berkas` `` | kode sebaris (monospasi; tidak dimiringkan, tidak diperiksa lint) |
| `<br>` | pindah baris di dalam sel tabel |

Contoh pasal (hierarki Lampiran II UU 12/2011: ayat → huruf → angka → `1)` → `a)`):

```
### Pasal 5
### PEMBAYARAN
(1) PIHAK PERTAMA membayar Nilai Perjanjian dalam 2 (dua) termin:
    a. termin I sebesar 50% (lima puluh persen) setelah Perjanjian ditandatangani; dan
    b. termin II sebesar 50% (lima puluh persen) setelah Berita Acara Serah Terima ditandatangani.
(2) Pembayaran dilakukan paling lama 14 (empat belas) Hari Kerja setelah tagihan diterima.
```

## Blok

### `::: label [lebar_cm]` — label : isi (identitas, konsiderans, diktum, kepala surat)

Baris `Label | isi`; baris `| isi` melanjutkan label di atasnya. Isi boleh berpenanda
dan bersarang. Lebar kolom label default 3,5 cm; untuk konsiderans SK dengan Bookman 12 pakai 3,8 agar "Memperhatikan" muat.

```
::: label 3.2
Nama | Budi Santoso
NIK | 3171xxxxxxxxxxxx
Alamat | Jalan Merdeka Nomor 1, Jakarta Pusat
:::

::: label 3.2
Menimbang | a. bahwa ...;
| b. bahwa berdasarkan pertimbangan sebagaimana dimaksud dalam huruf a, perlu menetapkan Keputusan ... tentang ...;
Mengingat | 1. Undang-Undang Nomor ...;
| 2. Peraturan Pemerintah Nomor ...;
:::
```

### `::: ttd [kanan] [rata-kiri]` — blok tanda tangan (tanpa garis)

Kolom dipisah `|`. Sel khusus: `[ttd]` = ruang tanda tangan, `[meterai]` = kotak
"METERAI Rp10.000" + ruang tanda tangan. `kanan` = satu kolom di separuh kanan
(SK, surat dinas, surat kuasa satu pihak).

```
::: ttd
PIHAK PERTAMA, | PIHAK KEDUA,
**PT MAJU JAYA** | **CV SENTOSA**
[meterai] | [meterai]
__Budi Santoso__ | __Ani Lestari__
Direktur Utama | Direktur
:::
```

### `::: catatan [JUDUL]` — kotak catatan/peringatan berarsir

```
::: catatan PERHATIAN
Pastikan ruang penyimpanan tersisa paling sedikit 20% (dua puluh persen).
:::
```

### `::: tabel [rasio]` — tabel bergaris, baris pertama = kepala (berarsir)

```
::: tabel 1,5,3
No. | Uraian | Nilai
1. | Termin I | Rp50.000.000,00
:::
```

## Perintah

```bash
python scripts/build_docx.py naskah.md            # -> naskah.docx
python scripts/build_docx.py naskah.md --pdf      # + PDF via LibreOffice untuk pratinjau
python scripts/lint.py naskah.md                  # periksa sebelum build
python scripts/lint.py dokumen-klien.docx         # periksa .docx yang sudah ada
python scripts/terbilang.py rp 1500000            # Rp1.500.000,00 (satu juta lima ratus ribu rupiah)
python scripts/terbilang.py tanggal 2026-10-24    # Sabtu, tanggal 24 (dua puluh empat) bulan ...
```

Catatan Word: blok tanda tangan, tabel pendek (≤15 baris), dan takarir otomatis ditahan agar tidak
terpisah dari teks sebelumnya. Verifikasi akhir paling akurat di MS Word; LibreOffice kadang
memotong halaman sedikit berbeda.
Nomor halaman dan daftar isi adalah field; Word memperbaruinya otomatis saat membuka
atau mencetak. Nomor butir ditulis sebagai teks (bukan auto-numbering Word) supaya
tidak berantakan saat disunting pihak lain; jika menyisipkan butir, nomori ulang manual.
