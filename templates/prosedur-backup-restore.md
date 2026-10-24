---
profil: dokumen
kepala: SOP-TI-[..] | Prosedur Rekam Cadang dan Pemulihan Data | Versi 1.0
klasifikasi: Internal
---
%% Lihat jenis/kebijakan-sop.md. Frekuensi HANYA ditulis di matriks jadwal (6.1); bagian lain merujuk ke sana.
%% Bank umum: POJK 11/POJK.03/2022 + PADK OJK 1/2026 + SEOJK 29/SEOJK.03/2022. JANGAN kutip SEOJK 21/2017 (dicabut 1 Maret 2026).
%% Sampul (tambahkan "kop: logo.png" di frontmatter bila ada)
[[spasi 6]]
# PROSEDUR REKAM CADANG (*BACKUP*) DAN PEMULIHAN (*RESTORE*) DATA
[[spasi 2]]
::: label 4.5
Nomor Dokumen | SOP-TI-[..]
Versi | 1.0
Tanggal Berlaku | [24 Oktober 2026]
Pemilik Dokumen | [Divisi/Satuan Kerja Teknologi Informasi]
Klasifikasi | Internal
:::
[[spasi 8]]
<> **PT [NAMA PERUSAHAAN]**
<> [TAHUN]
[[halaman-baru]]
## LEMBAR PENGESAHAN
::: tabel 2.2,3,3,3
Uraian | Disusun oleh | Diperiksa oleh | Disetujui oleh
Jabatan | [Jabatan] | [Jabatan] | [Jabatan]
Nama | [Nama] | [Nama] | [Nama]
Tanda Tangan | <br><br><br> | <br><br><br> | <br><br><br>
Tanggal | [..] | [..] | [..]
:::
## RIWAYAT PERUBAHAN
::: tabel 1,1.8,1.8,4,2,2
Versi | Tanggal | Bagian | Ringkasan Perubahan | Penyusun | Disetujui
1.0 | [..] | Seluruh | Terbitan pertama | [Nama] | [Nama]
:::
## DAFTAR DISTRIBUSI
::: tabel 1.2,5,2,2
No. Salinan | Unit/Jabatan Penerima | Media | Tanggal
1 | [Unit] | Elektronik | [..]
:::
[[halaman-baru]]
## DAFTAR ISI
[[daftar-isi]]
[[halaman-baru]]
#. Tujuan
Prosedur ini menetapkan langkah rekam cadang (*backup*), pemulihan (*restore*), dan uji pemulihan data untuk memastikan data dan sistem kritikal [PT ..] dapat dipulihkan sesuai dengan sasaran titik pemulihan (RPO) dan sasaran waktu pemulihan (RTO) yang ditetapkan dalam analisis dampak bisnis.
#. Ruang Lingkup
Prosedur ini berlaku untuk:
1. sistem dan basis data sebagaimana tercantum dalam Matriks Jadwal Rekam Cadang (Tabel 2);
2. objek rekam cadang berupa data, basis data, kode sumber, konfigurasi, citra (*image*) sistem, dan log; dan
3. seluruh media dan lokasi penyimpanan rekam cadang, baik di Pusat Data maupun di Pusat Pemulihan Bencana (DRC).
#. Referensi
1. Peraturan Otoritas Jasa Keuangan Nomor 11/POJK.03/2022 tentang Penyelenggaraan Teknologi Informasi oleh Bank Umum.
2. Peraturan Anggota Dewan Komisioner OJK Nomor 1 Tahun 2026 tentang Penyelenggaraan Teknologi Informasi oleh Bank Umum.
3. Surat Edaran OJK Nomor 29/SEOJK.03/2022 tentang Ketahanan dan Keamanan Siber bagi Bank Umum.
4. Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi.
5. ISO/IEC 27001:2022, kontrol A.8.13 *Information backup*.
6. [Kebijakan Teknologi Informasi Nomor ..]; [Prosedur Manajemen Perubahan Nomor ..].
#. Definisi dan Singkatan
::: tabel 3,9
Istilah | Definisi
Rekam Cadang Penuh | salinan seluruh data yang dipilih pada suatu waktu.
Rekam Cadang Inkremental | salinan data yang berubah sejak rekam cadang terakhir dalam bentuk apa pun.
Rekam Cadang Diferensial | salinan data yang berubah sejak rekam cadang penuh terakhir.
RPO (*Recovery Point Objective*) | batas maksimum periode data yang dapat hilang, diukur mundur dari saat gangguan.
RTO (*Recovery Time Objective*) | batas waktu maksimum untuk memulihkan layanan setelah gangguan.
DRC | Pusat Pemulihan Bencana (*Disaster Recovery Center*).
:::
#. Tanggung Jawab
Tabel: Pembagian tanggung jawab (R = pelaksana, A = penanggung jawab akhir, C = dikonsultasikan, I = diinformasikan)
::: tabel 5,1.8,1.8,1.8,1.8
Kegiatan | Operator Pusat Data | Administrator Basis Data | Kepala Infrastruktur | Pemilik Data
Menjalankan dan memantau rekam cadang | R | C | A | I
Melakukan pemulihan atas permintaan | I | R | A | C
Melaksanakan uji pemulihan berkala | C | R | A | I
Mengkaji ulang prosedur | I | C | R/A | C
:::
#. Ketentuan Umum
##. Matriks Jadwal Rekam Cadang
Tabel: Matriks jadwal rekam cadang
::: tabel 2.6,1.8,2.6,1.6,1.4,2.2
Sistem/Basis Data | Jenis | Frekuensi dan Waktu | Retensi | RPO | Lokasi
[Core Banking] | Penuh | Minggu, pukul 01.00 WIB | [12 bulan] | 24 jam | Pusat Data dan DRC
[Core Banking] | Inkremental | Senin s.d. Sabtu, pukul 01.00 WIB | [35 hari] | 24 jam | Pusat Data dan DRC
[..] | [..] | [..] | [..] | [..] | [..]
:::
Rekam cadang penuh wajib dilakukan juga segera setelah perubahan sistem yang mendasar.
##. Retensi dan Pemusnahan
1. Masa retensi mengikuti klasifikasi data; catatan keuangan disimpan paling singkat 10 (sepuluh) tahun sesuai dengan Undang-Undang Nomor 8 Tahun 1997 tentang Dokumen Perusahaan.
2. Media yang habis masa retensinya dimusnahkan sesuai dengan klasifikasinya dan dibuatkan berita acara pemusnahan.
##. Media, Lokasi, Pelabelan, dan Enkripsi
1. Salinan rekam cadang wajib disimpan di Pusat Data dan di lokasi *offsite*/DRC yang terpisah secara fisik dari Pusat Data.
2. Setiap media diberi label yang memuat nama sistem, tanggal, jenis rekam cadang, dan jadwal retensi.
3. Rekam cadang yang memuat data berklasifikasi Rahasia wajib dienkripsi; kunci enkripsi dikelola terpisah dari media.
##. Uji Pemulihan
1. Uji pemulihan sampel dilakukan setiap bulan.
2. Uji pemulihan penuh untuk sistem kritikal dilakukan paling sedikit 1 (satu) kali dalam 3 (tiga) bulan, di luar uji coba Rencana Pemulihan Bencana tahunan.
3. Uji yang gagal wajib dianalisis akar masalahnya dan diuji ulang.
#. Uraian Prosedur
##. Rekam Cadang Harian
::: tabel 0.7,5.4,2.4,2.8
No. | Langkah | Pelaksana | Keluaran/Rekaman
1. | Memeriksa status *job* rekam cadang pada konsol sesuai dengan Matriks Jadwal Rekam Cadang (Tabel 2). | Operator Pusat Data | Daftar Periksa Operasional Harian
2. | Apakah *job* berhasil dan *checksum* valid?<br>Ya → langkah 4; Tidak → langkah 3. | Operator Pusat Data | –
3. | Menjalankan ulang *job* paling banyak 1 (satu) kali; jika tetap gagal, membuat tiket insiden dan mengeskalasi ke Kepala Infrastruktur paling lambat 1 (satu) jam. | Operator Pusat Data | Tiket Insiden
4. | Memastikan replikasi salinan terenkripsi ke DRC berhasil. | Operator Pusat Data | Laporan Replikasi
5. | Mencatat hasil seluruh *job* pada Log Rekam Cadang Harian. | Operator Pusat Data | Log Rekam Cadang Harian
6. | Meninjau dan menyetujui Log Rekam Cadang Harian. | Kepala Infrastruktur | Log yang disetujui
:::
##. Pemulihan atas Permintaan
::: tabel 0.7,5.4,2.4,2.8
No. | Langkah | Pelaksana | Keluaran/Rekaman
1. | Mengajukan Formulir Permintaan Pemulihan yang memuat data, titik waktu, dan alasan. | Pemilik Data | Formulir Permintaan Pemulihan
2. | Menyetujui permintaan sesuai dengan kewenangan. | Kepala Infrastruktur | Formulir yang disetujui
3. | Memulihkan data ke lingkungan terpisah dan memverifikasi integritasnya. | Administrator Basis Data | Hasil Verifikasi
4. | Apakah Pemilik Data menyatakan data sesuai?<br>Ya → langkah 5; Tidak → langkah 3. | Pemilik Data | –
5. | Memindahkan data ke lingkungan produksi melalui prosedur manajemen perubahan. | Administrator Basis Data | Nomor Permintaan Perubahan
6. | Menyusun dan menandatangani Berita Acara Pemulihan. | Pemilik Data, Administrator Basis Data, Kepala Infrastruktur | Berita Acara Pemulihan
:::
%% Contoh perintah (sesuaikan dengan sistem pengguna):
%% ```
%% pg_restore --clean -d core_db_uji /backup/core_db_2026-10-24.dump
%% ```
##. Uji Pemulihan Berkala
[Uraikan langkah uji pemulihan dengan format tabel yang sama, termasuk kriteria keberhasilan: data utuh, waktu pemulihan tidak melebihi RTO.]
#. Rekaman
::: tabel 4,3,2.5,2.5
Rekaman | Pemilik | Lokasi | Retensi
Log Rekam Cadang Harian | Operator Pusat Data | [Sistem/folder] | [1 tahun]
Laporan Uji Pemulihan | Administrator Basis Data | [..] | [3 tahun]
Berita Acara Pemulihan | Kepala Infrastruktur | [..] | [5 tahun]
Register Media Rekam Cadang | Operator Pusat Data | [..] | [selama media digunakan]
:::
#. Kaji Ulang
Prosedur ini dikaji ulang paling sedikit 1 (satu) kali dalam 1 (satu) tahun atau sewaktu-waktu apabila terdapat perubahan sistem, organisasi, atau ketentuan.
#- Lampiran
1. Formulir Permintaan Pemulihan.
2. Format Berita Acara Pemulihan.
3. Format Laporan Uji Pemulihan.
