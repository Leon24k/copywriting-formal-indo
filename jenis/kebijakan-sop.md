# Kebijakan, SOP, Prosedur Backup–Restore, DRP/BCP (gaya ISO & perbankan)

Template:
- `templates/kebijakan.md`
- `templates/sop.md`
- `templates/prosedur-backup-restore.md`
- `templates/rencana-pemulihan-bencana.md`

Profil: `dokumen`. Pakai judul bernomor `#.`, `[[daftar-isi]]`, `kepala:`, dan `klasifikasi:`.
Riset per 24 Oktober 2026.

## Regulasi yang mewajibkan dokumen (perbankan Indonesia)

| Instrumen | Status | Inti untuk dokumentasi |
|---|---|---|
| **POJK 11/POJK.03/2022**, Penyelenggaraan TI oleh Bank Umum | berlaku | Lihat rincian di bawah tabel |
| **PADK OJK 1/2026** (berlaku 1 Maret 2026) | berlaku; **mencabut SEOJK 21/SEOJK.03/2017** | Lampiran I adalah pedoman penyelenggaraan TI: hierarki dokumen, operasional pusat data, *backup* (OJK: "rekam cadang"), DRP |
| **SEOJK 29/SEOJK.03/2022**, Ketahanan dan Keamanan Siber Bank Umum | berlaku | Rencana penanggulangan dan pemulihan insiden siber selaras dengan BCP/DRP; backup berdasarkan BIA; *cloud* wajib punya DRC terpisah secara geografis dengan RPO/RTO terdokumentasi |
| **BPR/BPRS** | POJK 75/2016 berlaku s.d. 18 Desember 2026, lalu diganti **POJK 34/2025** jo. PADK 43/2025 | *Backup* **setiap akhir hari**; uji DRP 2 tahun sekali (BPR layanan digital) atau 3 tahun sekali (BPR lain); DRC wajib bila modal inti ≥ Rp50 miliar atau ada layanan digital |
| **PBI 2/2024** jo. PADG 24/2024 (penyelenggara di bawah BI) | berlaku | Rencana pemulihan dengan "sasaran waktu pemulihan" dan "sasaran titik pemulihan" (RTO/RPO), tim tanggap insiden siber, notifikasi awal **1 jam** |
| **UU 27/2022 (PDP)** | berlaku; PP 33/2026 dilaporkan berlaku 16 Januari 2027 (**cek**) | Retensi diungkapkan; pemusnahan sesuai jadwal retensi; notifikasi kegagalan pelindungan **3 × 24 jam** |
| **UU 8/1997** Dokumen Perusahaan, Pasal 11 | berlaku | Catatan keuangan disimpan **10 tahun** |

Rincian POJK 11/POJK.03/2022:
- Direksi menetapkan kebijakan, standar, dan prosedur TI, lalu mengkaji ulangnya berkala (Pasal 3, 5).
- **DRP wajib** (Pasal 18):
  - diuji **paling sedikit 1 (satu) kali dalam 1 (satu) tahun** untuk seluruh aplikasi dan infrastruktur kritikal sesuai BIA, dengan melibatkan pengguna;
  - dikaji ulang setahun sekali;
  - mencakup bencana minor, mayor, dan katastrofik.
- Pusat Data dan DRC berlokasi di Indonesia (Pasal 35, 37).
- Insiden TI signifikan: notifikasi **24 jam**, laporan **5 hari kerja** (Pasal 60).

**Jangan mengutip SEOJK 21/2017 untuk dokumen yang berlaku setelah 1 Maret 2026.** Ini kesalahan yang
paling sering ditemukan di dokumen bank.

Definisi baku dari PADK 1/2026 (boleh dikutip):
- **Kebijakan**: ketentuan atau prinsip yang menggambarkan komitmen atau rencana Bank terhadap suatu masalah tertentu yang dinyatakan secara formal dan menjadi landasan kerja Bank.
- **Standar**: seperangkat aturan teknis yang harus dipatuhi.
- **Prosedur**: urutan kegiatan dari suatu proses penyelenggaraan TI yang melibatkan satu atau beberapa unit/fungsi.
- Siklus kaji ulang harus ditetapkan tertulis. Contoh PADK: kebijakan 5 tahun, standar 2 tahun, prosedur 1 tahun.
- **Rencana Pemulihan Bencana** (POJK 11/2022 Pasal 1): dokumen yang berisikan rencana dan langkah
  untuk menggantikan dan/atau memulihkan kembali akses data, perangkat keras, dan perangkat lunak
  yang diperlukan, agar Bank dapat menjalankan kegiatan operasional bisnis yang kritikal setelah
  adanya gangguan dan/atau bencana.

Leksikon OJK yang dianjurkan:
- *backup* dan *restore*, Pusat Data, Pusat Pemulihan Bencana (DRC);
- analisis dampak bisnis (BIA), kaji ulang, penginian, uji coba;
- "paling sedikit 1 (satu) kali dalam 1 (satu) tahun" (gaya kebijakan; di SOP cukup "paling sedikit 1 kali setahun").

## ISO: yang diharapkan auditor

- **Klausul 7.5** (ISO 9001, ISO/IEC 27001, ISO 22301): dokumen punya identitas (judul, tanggal,
  penyusun, nomor), format, tinjauan dan persetujuan, kendali perubahan dan versi, distribusi
  dan akses, penyimpanan, retensi, dan pemusnahan. ISO 9001:2026 terbit 16 September 2026 dengan
  masa transisi sekitar 3 tahun; kendali dokumen pada dasarnya tetap.
- **ISO/IEC 27001:2022 Lampiran A**:
  - 5.37 prosedur operasional terdokumentasi;
  - **8.13 cadangan informasi diuji berkala**;
  - 8.14 redundansi;
  - 5.29 dan 5.30 kesiapan TIK untuk kelangsungan usaha;
  - 5.12 dan 5.13 klasifikasi dan pelabelan;
  - 8.10 penghapusan informasi.
- **ISO/IEC 27002:2022 8.13**: catatan salinan cadangan yang akurat; **prosedur restore
  terdokumentasi**; cakupan dan frekuensi sesuai kebutuhan bisnis; lokasi jauh dari lokasi
  utama; uji media dan uji restore rutin; enkripsi.
- **ISO 22301:2019**: BIA dan penilaian risiko (8.2), strategi (8.3), rencana BC (8.4: tujuan,
  kriteria aktivasi, peran, komunikasi, sumber daya, *stand-down*), program latihan (8.5).
- **Yang dicari auditor di setiap prosedur**:
  - blok kendali dokumen;
  - bukti persetujuan;
  - riwayat perubahan;
  - tujuan dan ruang lingkup, referensi, definisi;
  - peran (RACI);
  - **langkah bernomor dengan pelaksana dan keluaran**;
  - titik keputusan;
  - rekaman (nama, pemilik, retensi);
  - formulir;
  - jadwal kaji ulang;
  - pernyataan salinan terkendali.
- **Temuan audit paling umum: praktik tidak sama dengan teks.** Contohnya prosedur menyebut
  mingguan, padahal log menunjukkan bulanan. Tulis frekuensi yang benar-benar dijalankan.

## Hierarki dokumen

Kebijakan → Standar/Pedoman → Prosedur/SOP → Instruksi Kerja/Juknis → Formulir/Rekaman.

- OJK memakai Kebijakan, Standar, dan Prosedur.
- Contoh nyata BRI:
  - Kebijakan;
  - Pedoman Pelaksanaan (Surat Edaran Direksi `SE.09-DIR/PPG/08/2026`);
  - Petunjuk Pelaksanaan `JL.26-PPG/09/2026`;
  - SOP `SO.19-PPG/09/2026`.
- Nama dan urutan berbeda per lembaga, jadi **ikuti hierarki milik pengguna**.

| Jenis | Isi | Disahkan | Kaji ulang |
|---|---|---|---|
| Kebijakan | prinsip, komitmen, "Bank wajib/menetapkan ..." | Direksi | 3–5 tahun |
| Standar/Pedoman | aturan teknis dan kerangka operasional | Direksi/kepala divisi | 2 tahun |
| Prosedur/SOP | urutan kegiatan lintas unit | kepala divisi | 1 tahun |
| Instruksi Kerja | langkah teknis satu peran: perintah, layar, hasil yang diharapkan | kepala unit | sesuai perubahan |

## Kendali dokumen (semua jenis)

1. **Sampul**: logo, nama entitas, judul, nomor dokumen, versi, tanggal berlaku, pemilik, klasifikasi.
2. **Kepala halaman** setiap halaman: `kepala: SOP-TI-012 | Prosedur ... | Versi 1.0` dan `klasifikasi: Internal`.
   Kaki halaman: "Halaman x dari y".
3. **Lembar Pengesahan**: tiga kolom **Disusun oleh | Diperiksa oleh | Disetujui oleh**, masing-masing
   memuat jabatan, nama, NIK/NIP, tanda tangan, dan tanggal. **Jangan menghilangkan "Diperiksa"**;
   ini cacat yang sering ditemukan. Pakai `::: ttd`.
4. **Riwayat Perubahan**: Versi | Tanggal | Bagian | Ringkasan Perubahan | Penyusun | Disetujui.
   Baris pertama "Terbitan pertama". Jangan biarkan kosong atau berisi "-".
5. **Versi**: 0.x untuk draf; 1.0 untuk pengesahan pertama; 1.1 untuk perubahan redaksional;
   2.0 untuk perubahan substansi yang perlu pengesahan ulang. Atau "Revisi 00/01" bila itu
   konvensi pengguna. Pilih satu dan konsisten.
6. **Nomor dokumen**: ikuti skema pengguna. Bila tidak ada, usulkan `KBJ-TI-001` (kebijakan),
   `PDM-` (pedoman), `SOP-TI-001` (prosedur), `IK-TI-001-01` (instruksi kerja), `FRM-TI-001-01` (formulir).
7. **Klasifikasi**: RAHASIA – TERBATAS – INTERNAL – PUBLIK. Contoh OJK: data nasabah = rahasia;
   aturan gaji = internal; informasi produk = publik.
8. **Daftar Distribusi**: No. Salinan | Unit/Jabatan | Media | Tanggal. Kaki halaman boleh memuat
   "BILA DICETAK, DOKUMEN INI TIDAK TERKENDALI".

## Kebijakan: struktur

1. Pendahuluan: Latar Belakang; Maksud dan Tujuan; Ruang Lingkup.
2. Dasar Hukum dan Referensi.
3. Definisi.
4. Pernyataan Kebijakan ("Bank wajib ...", "Bank menetapkan ...").
5. Organisasi, Wewenang, dan Tanggung Jawab (Direksi, Dewan Komisaris, Komite Pengarah TI, satuan kerja TI, manajemen risiko, audit intern).
6. Ketentuan Pokok per topik.
7. Pengecualian.
8. Pemantauan, Pelaporan, dan Sanksi.
9. Kaji Ulang: "dikaji ulang paling sedikit 1 (satu) kali dalam [3 (tiga)] tahun atau sewaktu-waktu apabila terdapat perubahan ketentuan".
10. Penutup: "Kebijakan ini mulai berlaku pada tanggal ditetapkan."

Kalimat kebijakan bersifat normatif: wajib, harus, dilarang, dapat (lihat `references/gaya-formal.md`).

## Prosedur/SOP: struktur

1. Tujuan
2. Ruang Lingkup
3. Referensi
4. Definisi dan Singkatan
5. Tanggung Jawab (RACI)
6. Ketentuan Umum (frekuensi, prasyarat, peringatan)
7. Uraian Prosedur (tabel langkah dan/atau diagram alir)
8. Rekaman (nama, pemilik, lokasi, retensi)
9. Indikator Kinerja/Mutu Baku
10. Lampiran (diagram alir, formulir)

**Pemerintahan (SOP AP)**: PermenPAN-RB 35/2012 masih berlaku.
- Tabel identitas 13 unsur: nomor, tanggal pembuatan, revisi, efektif, pengesahan, judul, dasar
  hukum, keterkaitan, peringatan, kualifikasi pelaksana, peralatan, pencatatan.
- Tabel diagram alir: No | Kegiatan | kolom per pelaksana | Mutu Baku (Kelengkapan, Waktu, Output) | Keterangan.
- Hanya 5 simbol: terminator, proses, keputusan, panah, konektor antarhalaman.
- Kegiatan ditulis dengan **kata kerja aktif tanpa subjek**: "Menyusun laporan".

### Menulis langkah prosedur (aturan wajib)

1. **Satu langkah = satu tindakan.** Awali dengan kata kerja aktif tanpa subjek ("Memverifikasi ...",
   "Menyalin ..."); pelaksana ditulis di kolom sendiri. Atau gaya perintah ("Verifikasi ...").
   **Pilih satu gaya per dokumen.**
2. Setiap langkah punya **keluaran/rekaman**.
3. Titik keputusan ditulis sebagai pertanyaan dengan cabang eksplisit:
   "Apakah job berhasil dan *checksum* valid? Ya → langkah 5; Tidak → langkah 4."
4. Langkah wajib ditulis "wajib"/"harus". **Jangan pakai "dapat" untuk langkah wajib**; "dapat" berarti boleh tidak dilakukan.
5. Batas waktu ditulis konkret: "paling lambat 1 jam", "sebelum pukul 05.00 WIB".
6. Jangan menomori "Mulai"/"Selesai" sebagai langkah.
7. Perintah dan nama berkas ditulis dalam blok kode atau `` `kode` ``.
8. Frekuensi di satu tempat (matriks jadwal); bagian lain merujuk ke sana. Ini mencegah
   kontradiksi "harian pukul 00.00" vs "setiap Minggu pukul 03.00".

Contoh tabel langkah:

```
::: tabel 0.6,5,2.4,2.6
No. | Langkah | Pelaksana | Keluaran/Rekaman
1. | Memeriksa status job backup pada konsol sesuai Matriks Jadwal Backup. | Operator Pusat Data | Daftar Periksa Operasional Harian
2. | Apakah job berhasil dan *checksum* valid?<br>Ya → langkah 4; Tidak → langkah 3. | Operator Pusat Data | –
3. | Menjalankan ulang job paling banyak 1 kali; jika tetap gagal, membuat tiket insiden dan mengeskalasi ke Supervisor Infrastruktur paling lambat 1 jam. | Operator / Supervisor | Tiket Insiden
4. | Mencatat hasil seluruh job pada Log Backup Harian. | Operator Pusat Data | Log Backup Harian
:::
```

## Prosedur Backup & Restore: isi minimum

Dasar: PADK 1/2026 Lampiran I; SEOJK 29/2022; ISO/IEC 27002:2022 8.13.

1. Objek: data, basis data, kode sumber, konfigurasi, *image* sistem, log, dokumentasi.
2. Jenis (penuh, inkremental, diferensial) dan frekuensi yang **diturunkan dari BIA/RPO**.
   Lakukan backup penuh setelah perubahan sistem yang mendasar.
3. Matriks jadwal per sistem: jenis, frekuensi, jendela waktu, RPO, pelaksana.
4. Retensi per klasifikasi data (catatan keuangan 10 tahun; jadwal retensi UU PDP).
5. Pelabelan media: penggunaan, tanggal, jadwal retensi.
6. Lokasi onsite dan **offsite/DRC** yang terpisah dari Pusat Data dan aman. *Cloud* berada di Indonesia, kecuali ada izin OJK.
7. Enkripsi dan pengelolaan kunci.
8. Pemantauan, penanganan job gagal, dan eskalasi.
9. **Uji restore berkala** dengan rekaman. Contoh: uji sampel bulanan; restore penuh sistem kritikal triwulanan; ditambah uji DRP tahunan.
10. Restore atas permintaan: formulir, persetujuan, restore ke lingkungan terpisah, verifikasi pemilik data, pemindahan ke produksi melalui manajemen perubahan, dan berita acara.
11. Backup sebelum perubahan (terkait manajemen perubahan).
12. Log perpindahan media dan akses repositori.
13. Pemusnahan media (*degaussing*/penghancuran sesuai klasifikasi) dengan berita acara.
14. Rekaman: log backup, laporan uji restore, berita acara restore, register media.
15. Kaji ulang tahunan.

Definisi:
- **backup penuh**: salinan seluruh data terpilih;
- **inkremental**: data yang berubah sejak backup terakhir dalam bentuk apa pun;
- **diferensial**: data yang berubah sejak backup **penuh** terakhir;
- **RPO**: batas maksimum data yang boleh hilang, diukur dalam waktu;
- **RTO**: batas waktu sampai layanan pulih.

## DRP/BCP: isi minimum

Dasar: POJK 11/2022 Pasal 18; PADK 1/2026 Bab IV.3; ISO 22301.

1. Pendahuluan.
2. Kebijakan dan Tata Kelola DRP: tim (koordinator, bisnis, TI), **wewenang deklarasi bencana**.
3. Hasil BIA: tabel aplikasi kritikal | MTD | RTO | RPO | sumber daya minimum | ketergantungan.
4. Penilaian risiko dan skenario minor, mayor, dan katastrofik.
5. Strategi pemulihan beserta alasannya.
6. Profil Pusat Data dan DRC: eksposur risiko berbeda, kompatibel, tersinkron, akses terbatas, waktu tempuh.
7. Prosedur tanggap darurat dan deklarasi.
8. Prosedur pemulihan sistem per aplikasi, urut prioritas.
9. Prosedur sinkronisasi data: rekonsiliasi transaksi selama pemulihan.
10. Prosedur kembali ke lokasi semula.
11. Komunikasi dan pelaporan:
    - pohon panggilan dan saluran alternatif;
    - OJK 24 jam / 5 hari kerja;
    - pelindungan data pribadi 3 × 24 jam;
    - BI 1 jam untuk penyelenggara di bawah BI.
12. Program uji coba:
    - **paling sedikit 1 (satu) kali dalam 1 (satu) tahun**;
    - rencana dan skenario uji;
    - laporan ke Direksi: tujuan tercapai, selisih dengan DRP, tindakan perbaikan;
    - **uji ulang bila gagal**.
13. Pemeliharaan dan distribusi: salinan disimpan di lokasi alternatif; pembaruan setelah perubahan sistem, personel, atau pemasok.
14. Lampiran: pohon panggilan, kontak, inventaris, *runbook*, formulir.

BCP menambahkan kelangsungan unit bisnis: lokasi kerja alternatif, prosedur manual, personel
pengganti, dan manajemen krisis.

## Cacat yang ditemukan di dokumen nyata

Dari pembedahan SOP backup Pemkot Surakarta dan sebuah universitas, kebijakan SMKI Diskominfo
Batam dan Telkom University, prosedur manajemen perubahan Telkom, dan pedoman Bank Ina:

| Cacat | Pencegahan |
|---|---|
| Frekuensi saling bertentangan dalam satu dokumen | satu matriks jadwal sebagai sumber tunggal |
| Langkah wajib ditulis "dapat dilakukan", atau pasif tanpa pelaku | wajib/harus + kolom pelaksana |
| Dokumen "Backup dan Restore" tanpa langkah restore | struktur template |
| Tidak ada RPO/RTO, retensi, offsite, enkripsi, atau uji restore | daftar isi minimum di atas |
| Dasar hukum tidak relevan atau usang (UU ITE tanpa perubahannya; SEOJK 21/2017 setelah Maret 2026) | tabel regulasi di atas; `[VERIFIKASI]` |
| Penomoran judul rusak (1.2 → 1.1.1 → 1.2.3) | judul bernomor otomatis `#.` |
| Riwayat revisi kosong; tidak ada pemeriksa | template kendali dokumen |
| Salah ketik ("bakup", "terkair", "Sekertaris"), label campur bahasa | lint KATA + `references/gaya-formal.md` |
| Mulai/Selesai dinomori sebagai langkah | aturan menulis langkah |
