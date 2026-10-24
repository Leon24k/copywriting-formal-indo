# Spesifikasi: BRD, FSD/SRS/SKPL, TSD/SDD/DPPL

Template: `templates/brd.md`, `templates/fsd.md`, `templates/tsd.md`.
Profil `dokumen`, dengan judul bernomor `#.` dan `[[daftar-isi]]`.
Gaya kalimat: `references/gaya-formal.md` §3–4. Wajib dibaca, karena kata modal dan kata yang tidak terukur adalah inti spesifikasi.

## Membedakan dokumen

| | BRD | FSD / SRS / SKPL | TSD / SDD / DPPL |
|---|---|---|---|
| Menjawab | **mengapa** dan **apa** kebutuhan bisnis | **apa** yang dilakukan sistem (perilaku yang teramati) | **bagaimana** sistem dibangun |
| Acuan | ISO/IEC/IEEE 29148 (BRS/StRS) | 29148 (SyRS/SRS); IEEE 830; SKPL | IEEE 1016 (SDD); ISO/IEC/IEEE 42010; DPPL |
| Pembaca | sponsor, pemilik bisnis | analis, *product owner*, QA, pengembang | arsitek, pengembang, operasional |
| ID | `KB-001` (kebutuhan bisnis), `AB-001` (aturan bisnis) | `KF-001` (fungsional), `KNF-001` (nonfungsional), `UC-001` | `KT-001` (keputusan teknis) |

Di Indonesia, SKPL adalah terjemahan IEEE 830 dan dipakai luas di kampus dan proyek pemerintah.
DPPL adalah pasangan desainnya.

Pemerintah (SPBE):
- Perpres 95/2018 menyerahkan standar teknis aplikasi kepada menteri. Aturannya sekarang
  **Permenkomdigi 6/2025**, yang mencakup dokumentasi; rincian dokumen yang diwajibkan belum terverifikasi.
- Keamanan aplikasi: Peraturan BSSN 4/2021.
- Contoh standar daerah, Pemda DIY: pada tahap implementasi wajib ada **Spesifikasi Aplikasi**
  (deskripsi, antarmuka, fitur, pengguna, batasan, asumsi, *use case*, *sequence diagram*, ERD,
  definisi data), lalu dokumen pengujian kelaikan dan serah terima (laporan akhir, manual, kode sumber, dokumentasi API).

## Struktur

**BRD**:
1. Pendahuluan (Latar Belakang dan Permasalahan, Tujuan dan Indikator Keberhasilan, Ruang Lingkup termasuk/tidak termasuk, Definisi, Referensi)
2. Pemangku Kepentingan
3. Proses Bisnis Saat Ini dan yang Diharapkan
4. Kebutuhan Bisnis (`KB-001`)
5. Aturan Bisnis (`AB-001`)
6. Batasan, Asumsi, dan Risiko
7. Kriteria Keberhasilan
8. Persetujuan

**FSD / SRS / SKPL**:
1. Pendahuluan: Tujuan; Ruang Lingkup; Definisi, Istilah, dan Singkatan; **Aturan Penomoran Kebutuhan**; Referensi; Ikhtisar Dokumen
2. Gambaran Umum Sistem: perspektif/konteks; fungsi utama; **Pengguna dan Peran** (tabel Peran | Tugas | Hak Akses); batasan; lingkungan operasi; asumsi dan ketergantungan
3. Kebutuhan Fungsional: per fitur; `KF-001` + spesifikasi *use case* atau cerita pengguna; alur proses; aturan validasi; laporan
4. Kebutuhan Antarmuka: pengguna (layar), perangkat lunak/sistem lain, komunikasi
5. Kebutuhan Data: entitas, kamus data, retensi
6. Kebutuhan Nonfungsional `KNF-001`: kinerja, ketersediaan, keamanan, kegunaan, kepatuhan regulasi, audit/log
7. Kriteria Penerimaan
8. Matriks Keterlacakan (KB → KF → kasus uji)
9. Lampiran (rancangan layar, contoh laporan)

**TSD / SDD / DPPL**:
1. Pendahuluan
2. Arsitektur: konteks, kontainer, komponen; keputusan teknis `KT-001` beserta alasannya
3. Tumpukan Teknologi dan Lingkungan (pengembangan, uji, produksi)
4. Model Data: ERD, kamus data, migrasi
5. Antarmuka dan Integrasi: spesifikasi API (*endpoint*, metode, permintaan/respons, kode kesalahan, autentikasi)
6. Desain Keamanan: autentikasi, otorisasi, enkripsi, log audit
7. Penanganan Kesalahan dan Log
8. Kinerja dan Kapasitas
9. Penerapan (*Deployment*) dan Topologi
10. *Backup* dan *Restore* (RPO/RTO): rujuk prosedur backup–restore
11. Pemantauan
12. Rencana Migrasi dan Pengembalian (*Rollback*)
13. Keterlacakan ke KF/KNF

## Menulis kebutuhan

**Karakteristik setiap kebutuhan** (29148):
- perlu, tepat, tidak ambigu, lengkap;
- **tunggal** (satu kebutuhan satu pernyataan);
- layak, **dapat diverifikasi**, benar, sesuai standar.

Kumpulan kebutuhan harus lengkap, konsisten, dan dapat divalidasi.

**Pola kalimat** (kondisi, subjek, aksi, objek, batasan):
- Fungsional: `[Kondisi], sistem harus [kata kerja aktif] [objek] [batasan].`
  > KF-012 Ketika pengguna menekan tombol *Simpan*, sistem harus menyimpan data formulir paling lama 2 detik setelah tombol ditekan.
- Nonfungsional: `Sistem harus [atribut] [nilai terukur] [kondisi ukur].`
  > KNF-003 Sistem harus tersedia paling sedikit 99,5% per bulan, di luar jendela pemeliharaan terjadwal.
- Larangan:
  > KNF-007 Sistem tidak boleh menyimpan kata sandi dalam bentuk teks polos.
- Cerita pengguna: "Sebagai [peran], saya ingin [kemampuan] agar [manfaat]."

**Kata modal** (BSN): harus / tidak boleh / sebaiknya / boleh / dapat (kemampuan).
- **Jangan "akan"** untuk kebutuhan.
- **Jangan "wajib"** di spesifikasi.

**Kata terlarang tanpa angka**: cepat, mudah, ramah pengguna, optimal, memadai, sebisa mungkin,
jika memungkinkan, dan lain-lain, selalu, tidak pernah, semua.

**Pelaku jelas**: "Notifikasi dikirimkan" → "Sistem harus mengirim notifikasi ...".

**ID**:
- awalan per jenis, nomor berlebar tetap: `KF-001`, `KNF-001`, `UC-001`;
- **tidak pernah dipakai ulang** dan **tidak dicampur antarjenis**;
- jelaskan skemanya di "Aturan Penomoran Kebutuhan";
- tuliskan ID di awal sel/baris.

**Atribut** yang lazim dicantumkan: ID, deskripsi, prioritas (Wajib Ada / Sebaiknya Ada / Bila Memungkinkan, atau MoSCoW), sumber (KB), kriteria penerimaan, status.

**Spesifikasi *use case***, ditulis sebagai tabel dua kolom (`::: tabel 3,9`):
ID | Nama | Aktor | Prakondisi | Pemicu | Alur Utama | Alur Alternatif | Alur Pengecualian | Pascakondisi | Kebutuhan Terkait.

**Kriteria penerimaan** memakai kata kunci Gherkin bahasa Indonesia resmi (Cucumber), supaya
dapat diotomasi:
- `Skenario:`;
- `Diketahui` (Given), `Ketika` (When), `Maka` (Then), `Dan`, `Tetapi`;
- **"Diberikan" bukan kata kunci Cucumber.**

```
Skenario: Pengguna menyimpan formulir yang valid
  Diketahui pengguna telah masuk sebagai Petugas Teller
  Ketika pengguna mengisi seluruh isian wajib dan menekan Simpan
  Maka sistem menampilkan pesan "Data berhasil disimpan" paling lama 2 detik
```

Tulis kriteria di blok kode supaya rata kiri dan tidak diperiksa lint.

**API** di TSD, satu tabel per *endpoint*:
Metode dan jalur | Deskripsi | Autentikasi | Parameter | Contoh permintaan (blok kode) | Contoh respons | Kode kesalahan (tabel Kode | Arti | Tindakan klien).

## Cacat yang ditemukan pada SKPL/DPPL nyata

Dari pembedahan templat SKPL UTDI, SKPL Telkom University "SISTA", DPPL "Butik Amara", DPPL ATM,
dan standar dokumentasi Pemda DIY:

| Cacat | Pencegahan |
|---|---|
| Aturan ID menyebut `FR-999`, tetapi contohnya memakai `NF-01` untuk kebutuhan fungsional; ID campur antarjenis; lebar nomor tidak tetap | lint SPEK (ID ganda/campur) |
| "Sistem **akan** menampilkan ..." | lint SPEK ("akan" dalam kebutuhan) |
| NFR "Tidak pernah gagal", "Menyesuaikan" | lint SPEK (kata tidak terukur) |
| Sisa salin-tempel: produk "SISTA" tetapi tabel menyebut "PELITIKA"; *use case* "SparePart" di sistem butik | checklist: cocokkan nama dengan sampul |
| Lingkungan bertentangan (MySQL vs MS Access) | satu sumber kebenaran |
| Judul campur bahasa ("Data Requirement", "Non Functional Requirement Summary") | gaya §5 |
| "di akses", "dimana", "kedepannya", "Autentifikasi", "mengenerate" | lint KATA |
| Kata ganda dan rekatan suntingan ("yang yang", "LingkunganOperasi") | baca ulang |
| Padanan keliru ("Kerangka Acuan Kerja (*Project Management Plan*)") | jangan memasangkan istilah yang tidak setara |
