---
profil: dokumen
kepala: FSD-[KODE]-[..] | Spesifikasi Fungsional [Nama Sistem] | Versi 0.1
klasifikasi: Internal
---
%% FSD/SRS/SKPL. Lihat jenis/spesifikasi.md. Kebutuhan: "harus" (bukan "akan"/"wajib"), terukur, satu pernyataan, ber-ID tetap.
[[spasi 6]]
# SPESIFIKASI KEBUTUHAN FUNGSIONAL
# [NAMA SISTEM]
[[spasi 2]]
::: label 4.5
Nomor Dokumen | FSD-[KODE]-[..]
Versi | 0.1 (draf)
Tanggal | [..]
Pemilik Dokumen | [Unit/Product Owner]
Klasifikasi | Internal
:::
[[halaman-baru]]
## LEMBAR PENGESAHAN
::: tabel 2.2,3,3,3
Uraian | Disusun oleh | Diperiksa oleh | Disetujui oleh
Jabatan | [Analis Bisnis] | [Kepala Pengembangan] | [Pemilik Bisnis]
Nama | [Nama] | [Nama] | [Nama]
Tanda Tangan | <br><br><br> | <br><br><br> | <br><br><br>
Tanggal | [..] | [..] | [..]
:::
## RIWAYAT PERUBAHAN
::: tabel 1,1.8,1.8,4,2,2
Versi | Tanggal | Bagian | Ringkasan Perubahan | Penyusun | Disetujui
0.1 | [..] | Seluruh | Draf awal | [Nama] | –
:::
## DAFTAR ISI
[[daftar-isi]]
[[halaman-baru]]
#. Pendahuluan
##. Tujuan
Dokumen ini menetapkan kebutuhan fungsional dan nonfungsional [Nama Sistem] sebagai dasar perancangan, pengembangan, dan uji penerimaan.
##. Ruang Lingkup
[Nama Sistem] mencakup [fitur/proses utama]. Dokumen ini tidak mencakup [pengecualian].
##. Definisi, Istilah, dan Singkatan
::: tabel 3,9
Istilah | Definisi
[Istilah] | [definisi].
:::
##. Aturan Penomoran Kebutuhan
::: tabel 2.5,9.5
Awalan | Arti
KF-nnn | kebutuhan fungsional
KNF-nnn | kebutuhan nonfungsional
UC-nnn | kasus penggunaan (*use case*)
:::
Nomor yang telah dipakai tidak boleh digunakan kembali, termasuk untuk kebutuhan yang dihapus.
##. Referensi
1. [Dokumen Kebutuhan Bisnis Nomor ..].
2. [Kebijakan/regulasi yang relevan].
#. Gambaran Umum Sistem
##. Konteks Sistem
[Uraian posisi sistem terhadap sistem lain.]
[[gambar diagram-konteks.png]]
Gambar: Diagram konteks [Nama Sistem]
##. Pengguna dan Peran
::: tabel 3,5,4
Peran | Tugas | Hak Akses
[Petugas] | [..] | [..]
[Supervisor] | [..] | [..]
:::
##. Batasan, Asumsi, dan Ketergantungan
1. [Batasan, mis. sistem berjalan pada peramban Chrome dan Edge versi terbaru].
2. [Asumsi].
#. Kebutuhan Fungsional
##. [Fitur 1]
::: tabel 1.8,6.8,1.8,1.6
ID | Kebutuhan | Prioritas | Sumber
KF-001 | Sistem harus [kata kerja aktif] [objek] [batasan terukur]. | Wajib Ada | KB-001
KF-002 | Ketika [kondisi], sistem harus [..]. | Wajib Ada | KB-001
:::
###. Spesifikasi Kasus Penggunaan UC-001
::: tabel 3,9
Unsur | Uraian
ID dan Nama | UC-001 [Nama kasus penggunaan]
Aktor | [Peran]
Prakondisi | [..]
Pemicu | [..]
Alur Utama | 1. [Aktor] [..].<br>2. Sistem [..].
Alur Alternatif | [..]
Alur Pengecualian | [..]
Pascakondisi | [..]
Kebutuhan Terkait | KF-001, KF-002
:::
#. Kebutuhan Antarmuka
##. Antarmuka Pengguna
[Rancangan layar terlampir; aturan validasi per isian.]
##. Antarmuka Sistem Lain
::: tabel 3,3,3,3
Sistem | Arah | Metode | Data
[..] | [masuk/keluar] | [API REST/berkas] | [..]
:::
#. Kebutuhan Data
::: tabel 3,3,2,4
Entitas | Atribut Utama | Retensi | Keterangan
[..] | [..] | [..] | [..]
:::
#. Kebutuhan Nonfungsional
::: tabel 1.8,6.8,1.8,1.6
ID | Kebutuhan | Kategori | Cara Verifikasi
KNF-001 | Sistem harus tersedia paling sedikit 99,5% per bulan, di luar jendela pemeliharaan terjadwal. | Ketersediaan | Laporan pemantauan
KNF-002 | Sistem harus menampilkan hasil pencarian paling lama 3 detik untuk 95% permintaan pada 200 pengguna bersamaan. | Kinerja | Uji beban
KNF-003 | Sistem tidak boleh menyimpan kata sandi dalam bentuk teks polos. | Keamanan | Telaah kode
:::
#. Kriteria Penerimaan
```
Skenario: [judul skenario]
  Diketahui [keadaan awal]
  Ketika [tindakan]
  Maka [hasil yang dapat diverifikasi]
```
#. Matriks Keterlacakan
::: tabel 2.5,3,3,3.5
Kebutuhan Bisnis | Kebutuhan Sistem | Kasus Uji | Status
KB-001 | KF-001, KF-002 | UJI-001 | [..]
:::
#- Lampiran
1. Rancangan layar.
2. Contoh laporan.
