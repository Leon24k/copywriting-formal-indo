---
profil: dokumen
kepala: SOP-TI-012 | Prosedur Rekam Cadang dan Pemulihan Data Core Banking | Versi 1.0
klasifikasi: Internal
---
%% Contoh terisi (data fiktif) yang dipakai untuk demo README.
[[spasi 6]]
# PROSEDUR REKAM CADANG (*BACKUP*) DAN PEMULIHAN (*RESTORE*) DATA CORE BANKING
[[spasi 2]]
::: label 4.5
Nomor Dokumen | SOP-TI-012
Versi | 1.0
Tanggal Berlaku | 1 November 2026
Pemilik Dokumen | Divisi Teknologi Informasi
Klasifikasi | Internal
:::
[[spasi 8]]
<> **PT BANK CONTOH NUSANTARA Tbk**
<> 2026
[[halaman-baru]]
## LEMBAR PENGESAHAN
::: tabel 2.2,3,3,3
Uraian | Disusun oleh | Diperiksa oleh | Disetujui oleh
Jabatan | Kepala Bagian Infrastruktur | Kepala Divisi Manajemen Risiko | Direktur Operasional
Nama | Rina Wulandari | Andi Prasetyo | Budi Santoso
Tanda Tangan | <br><br><br> | <br><br><br> | <br><br><br>
Tanggal | 20 Oktober 2026 | 22 Oktober 2026 | 24 Oktober 2026
:::
## RIWAYAT PERUBAHAN
::: tabel 1,1.8,1.8,4,2,2
Versi | Tanggal | Bagian | Ringkasan Perubahan | Penyusun | Disetujui
1.0 | 24 Oktober 2026 | Seluruh | Terbitan pertama | Rina Wulandari | Budi Santoso
:::
[[halaman-baru]]
## DAFTAR ISI
[[daftar-isi]]
[[halaman-baru]]
#. Tujuan
Prosedur ini menetapkan langkah rekam cadang (*backup*), pemulihan (*restore*), dan uji pemulihan basis data *core banking* agar data dapat dipulihkan sesuai dengan sasaran titik pemulihan (RPO) 15 menit dan sasaran waktu pemulihan (RTO) 4 jam.
#. Ruang Lingkup
Prosedur ini berlaku untuk basis data *core banking* di Pusat Data Jakarta dan Pusat Pemulihan Bencana (DRC) Surabaya. Prosedur ini tidak mencakup rekam cadang perangkat pengguna akhir.
#. Referensi
1. Peraturan Otoritas Jasa Keuangan Nomor 11/POJK.03/2022 tentang Penyelenggaraan Teknologi Informasi oleh Bank Umum.
2. Peraturan Anggota Dewan Komisioner OJK Nomor 1 Tahun 2026 tentang Penyelenggaraan Teknologi Informasi oleh Bank Umum.
3. ISO/IEC 27001:2022, kontrol A.8.13 *Information backup*.
#. Ketentuan Umum
##. Matriks Jadwal Rekam Cadang
Tabel: Matriks jadwal rekam cadang basis data *core banking*
::: tabel 2.4,1.8,2.8,1.6,1.4,2.2
Objek | Jenis | Frekuensi dan Waktu | Retensi | RPO | Lokasi
Basis data *core banking* | Penuh | Minggu, pukul 01.00 WIB | 12 bulan | 15 menit | Pusat Data dan DRC
Basis data *core banking* | Inkremental | Senin—Sabtu, pukul 01.00 WIB | 35 hari | 15 menit | Pusat Data dan DRC
Log transaksi | Replikasi berkelanjutan | setiap 15 menit | 35 hari | 15 menit | DRC
:::
::: catatan PERHATIAN
Rekam cadang penuh harus dijalankan juga segera setelah perubahan sistem yang mendasar, sebelum sistem dikembalikan ke operasional.
:::
#. Uraian Prosedur
##. Rekam Cadang Harian
::: tabel 0.7,5.4,2.4,2.8
No. | Langkah | Pelaksana | Keluaran/Rekaman
1. | Memeriksa status *job* rekam cadang pada konsol sesuai dengan Tabel 1. | Operator Pusat Data | Daftar Periksa Operasional Harian
2. | Apakah *job* berhasil dan *checksum* valid?<br>Ya → langkah 4; Tidak → langkah 3. | Operator Pusat Data | –
3. | Menjalankan ulang *job* paling banyak 1 (satu) kali; jika tetap gagal, membuat tiket insiden dan mengeskalasi ke Kepala Bagian Infrastruktur paling lambat 1 (satu) jam. | Operator Pusat Data | Tiket Insiden
4. | Memverifikasi replikasi salinan terenkripsi ke DRC. | Operator Pusat Data | Laporan Replikasi
5. | Mencatat hasil seluruh *job* pada Log Rekam Cadang Harian. | Operator Pusat Data | Log Rekam Cadang Harian
:::
##. Verifikasi Integritas
Operator Pusat Data menjalankan perintah berikut setelah setiap rekam cadang penuh:
```
pg_verifybackup /backup/corebanking/2026-11-01
sha256sum -c /backup/corebanking/2026-11-01/SHA256SUMS
```
#. Kaji Ulang
Prosedur ini dikaji ulang paling sedikit 1 (satu) kali dalam 1 (satu) tahun atau sewaktu-waktu apabila terdapat perubahan sistem, organisasi, atau ketentuan.
