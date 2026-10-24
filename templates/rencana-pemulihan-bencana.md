---
profil: dokumen
kepala: DRP-TI-[..] | Rencana Pemulihan Bencana | Versi 1.0
klasifikasi: Rahasia
---
%% DRP bank umum: POJK 11/POJK.03/2022 Pasal 18 (uji coba & kaji ulang paling sedikit 1 kali setahun) + PADK OJK 1/2026 Bab IV.3. Simpan salinan di lokasi alternatif.
[[spasi 6]]
# RENCANA PEMULIHAN BENCANA (*DISASTER RECOVERY PLAN*)
[[spasi 2]]
::: label 4.5
Nomor Dokumen | DRP-TI-[..]
Versi | 1.0
Tanggal Berlaku | [..]
Pemilik Dokumen | [Satuan Kerja TI]
Klasifikasi | Rahasia
:::
[[halaman-baru]]
## LEMBAR PENGESAHAN
::: tabel 2.2,3,3,3
Uraian | Disusun oleh | Diperiksa oleh | Disetujui oleh
Jabatan | [Jabatan] | [Jabatan] | [Direktur]
Nama | [Nama] | [Nama] | [Nama]
Tanda Tangan | <br><br><br> | <br><br><br> | <br><br><br>
Tanggal | [..] | [..] | [..]
:::
## RIWAYAT PERUBAHAN
::: tabel 1,1.8,1.8,4,2,2
Versi | Tanggal | Bagian | Ringkasan Perubahan | Penyusun | Disetujui
1.0 | [..] | Seluruh | Terbitan pertama | [Nama] | [Nama]
:::
## DAFTAR ISI
[[daftar-isi]]
[[halaman-baru]]
#. Pendahuluan
##. Tujuan
Rencana ini menetapkan langkah untuk menggantikan dan/atau memulihkan akses data, perangkat keras, dan perangkat lunak agar [Bank] dapat menjalankan kegiatan operasional bisnis yang kritikal setelah gangguan dan/atau bencana.
##. Ruang Lingkup
Rencana ini mencakup bencana minor, mayor, dan katastrofik yang memengaruhi [Pusat Data di ..].
##. Referensi
1. Peraturan Otoritas Jasa Keuangan Nomor 11/POJK.03/2022 tentang Penyelenggaraan Teknologi Informasi oleh Bank Umum.
2. Peraturan Anggota Dewan Komisioner OJK Nomor 1 Tahun 2026 tentang Penyelenggaraan Teknologi Informasi oleh Bank Umum.
3. Surat Edaran OJK Nomor 29/SEOJK.03/2022 tentang Ketahanan dan Keamanan Siber bagi Bank Umum.
4. ISO 22301:2019; ISO/IEC 27001:2022 kontrol A.5.29 dan A.5.30.
#. Tata Kelola
##. Tim Pemulihan Bencana
::: tabel 3.5,3.5,5
Peran | Nama/Jabatan | Tanggung Jawab
Koordinator | [..] | menyatakan keadaan bencana dan memimpin pemulihan.
Tim Aplikasi | [..] | [..]
Tim Infrastruktur dan Jaringan | [..] | [..]
Tim Komunikasi | [..] | komunikasi internal, nasabah, dan regulator.
:::
##. Wewenang Deklarasi Bencana
Keadaan bencana dinyatakan oleh [jabatan] berdasarkan kriteria pada Bagian 4.
#. Analisis Dampak Bisnis dan Penilaian Risiko
Tabel: Sasaran pemulihan aplikasi kritikal
::: tabel 3,1.6,1.6,1.6,4
Aplikasi/Layanan | MTD | RTO | RPO | Ketergantungan
[Core Banking] | [..] | [4 jam] | [15 menit] | [..]
:::
::: tabel 2.5,5,4
Skenario | Contoh | Strategi Pemulihan
Minor | [gangguan satu peladen] | [..]
Mayor | [gangguan sebagian Pusat Data] | [..]
Katastrofik | [Pusat Data tidak dapat digunakan] | pengalihan operasional ke DRC
:::
#. Prosedur Tanggap Darurat dan Deklarasi
::: tabel 0.7,5.4,2.4,2.8
No. | Langkah | Pelaksana | Keluaran/Rekaman
1. | [..] | [..] | [..]
:::
#. Prosedur Pemulihan Sistem
[Langkah per aplikasi, urut prioritas sesuai dengan Tabel 1.]
#. Prosedur Sinkronisasi Data
[Rekonsiliasi data DRC dengan data produksi dan pembukuan transaksi selama pemulihan.]
#. Prosedur Kembali ke Lokasi Semula
[..]
#. Komunikasi dan Pelaporan
1. Pohon panggilan dan saluran komunikasi alternatif tercantum dalam Lampiran.
2. Insiden TI signifikan dilaporkan kepada OJK dalam bentuk notifikasi awal paling lambat 24 (dua puluh empat) jam dan laporan paling lambat 5 (lima) hari kerja.
3. Kegagalan pelindungan data pribadi diberitahukan paling lambat 3 × 24 (tiga kali dua puluh empat) jam sesuai dengan Undang-Undang Nomor 27 Tahun 2022.
#. Uji Coba
1. Rencana ini diuji coba paling sedikit 1 (satu) kali dalam 1 (satu) tahun terhadap seluruh aplikasi dan infrastruktur kritikal dengan melibatkan pengguna.
2. Hasil uji coba dilaporkan kepada Direksi, memuat ketercapaian tujuan, selisih antara rencana dan hasil, serta tindakan perbaikan.
3. Uji coba yang gagal wajib dianalisis akar masalahnya dan diuji ulang.
#. Pemeliharaan dan Distribusi
1. Rencana ini dikaji ulang paling sedikit 1 (satu) kali dalam 1 (satu) tahun dan diperbarui setelah perubahan sistem, personel kunci, atau penyedia jasa.
2. Salinan Rencana ini disimpan di lokasi alternatif (DRC).
#- Lampiran
1. Pohon panggilan dan daftar kontak.
2. Inventaris perangkat dan aplikasi.
3. Panduan teknis (*runbook*) pemulihan.
