# Ketenagakerjaan: PKWT, PKWTT, Surat Peringatan, Peraturan Perusahaan

Template: `templates/pkwt.md`, `templates/surat-peringatan.md`. Profil: `kontrak`.

> **Status hukum.** Pasal 2–5 di bawah mengacu pada UU 13/2003 sebagaimana diubah UU 6/2023
> (Cipta Kerja), PP 35/2021, dan Putusan MK 168/PUU-XXI/2023. Putusan MK tersebut
> memerintahkan UU Ketenagakerjaan baru paling lambat sekitar Oktober 2026; per Agustus 2026,
> RUU-nya baru disetujui menjadi usul inisiatif DPR. **Sebelum menyusun, tanyakan atau cek
> apakah UU baru sudah diundangkan**, lalu sesuaikan rujukan pasal.

## PKWT: syarat yang tidak boleh dilanggar

| Syarat | Dasar | Akibat jika dilanggar |
|---|---|---|
| Tertulis, bahasa Indonesia, huruf Latin; bila dwibahasa, versi Indonesia yang berlaku | Pasal 57 UU 13/2003 (diubah; dimaknai ulang Putusan MK 168/2023) | demi hukum menjadi PKWTT |
| Hanya untuk pekerjaan **tidak tetap** (sekali selesai/sementara, ≤5 tahun, musiman, produk/kegiatan baru) | Pasal 59 | demi hukum menjadi PKWTT |
| Jangka waktu paling lama **5 (lima) tahun termasuk perpanjangan** | Pasal 8 PP 35/2021; Pasal 56 ayat (3) UU 13/2003 (Putusan MK 168/2023) | demi hukum menjadi PKWTT |
| **Dilarang masa percobaan** | Pasal 58 | klausul percobaan batal demi hukum; masa kerja tetap dihitung |
| Dicatatkan ke Kementerian Ketenagakerjaan secara daring paling lama 3 (tiga) hari kerja sejak ditandatangani (luring ke dinas paling lama 7 (tujuh) hari kerja) | Pasal 14 PP 35/2021 | dapat dianggap PKWTT |
| Uang kompensasi saat PKWT berakhir (masa kerja ≥1 bulan): 12 bulan = 1 bulan upah; <12 bulan = masa kerja/12 × 1 bulan upah | Pasal 15–17 PP 35/2021 | — |
| Upah tidak di bawah upah minimum | UU 13/2003 jo. PP 36/2021 (diubah PP 51/2023) | — |

**Isi wajib** perjanjian kerja (Pasal 54 ayat (1) UU 13/2003; Pasal 13 PP 35/2021):
- a. nama, alamat perusahaan, dan jenis usaha;
- b. nama, jenis kelamin, umur, dan alamat pekerja;
- c. jabatan atau jenis pekerjaan;
- d. tempat pekerjaan;
- e. besarnya upah dan cara pembayarannya;
- f. syarat kerja yang memuat hak dan kewajiban pengusaha dan pekerja;
- g. mulai dan jangka waktu berlakunya perjanjian kerja;
- h. tempat dan tanggal perjanjian kerja dibuat; dan
- i. tanda tangan para pihak.

Perjanjian kerja dibuat paling sedikit rangkap 2 (dua).

## Struktur PKWT

1. Judul **PERJANJIAN KERJA WAKTU TERTENTU**, nomor.
2. Pembukaan "Pada hari ini ..." (pakai `terbilang.py tanggal`).
3. Komparisi:
   - pengusaha: wakil + dasar kewenangan, selanjutnya disebut PIHAK PERTAMA;
   - pekerja: Nama, NIK, Jenis Kelamin, Tempat/Tanggal Lahir (umur), Alamat; selanjutnya disebut PIHAK KEDUA.
4. Premis: sifat pekerjaan tidak tetap dan kategori PKWT (berdasarkan jangka waktu / selesainya pekerjaan).
5. Pasal-pasal:
   1. Jabatan dan Jenis Pekerjaan
   2. Tempat Kerja
   3. Jangka Waktu (tanggal mulai–berakhir; batas 5 tahun)
   4. Waktu Kerja dan Lembur
   5. Upah dan Cara Pembayaran
   6. Tunjangan dan Fasilitas
   7. Jaminan Sosial (BPJS Ketenagakerjaan, BPJS Kesehatan)
   8. Cuti
   9. Hak dan Kewajiban
   10. Tata Tertib (rujuk Peraturan Perusahaan/PKB)
   11. Perpanjangan atau Pembaruan
   12. Berakhirnya Perjanjian
   13. Uang Kompensasi
   14. Kerahasiaan
   15. Penyelesaian Perselisihan (bipartit → mediasi di dinas ketenagakerjaan → Pengadilan Hubungan Industrial, UU 2/2004)
   16. Bahasa
   17. Penutup
6. Tanda tangan. Meterai pada salinan masing-masing pihak.

**Klausul terlarang:**
- masa percobaan;
- pelepasan hak atas uang kompensasi;
- "denda" pemotongan upah di luar ketentuan;
- penahanan ijazah asli tanpa dasar; banyak peraturan daerah melarangnya, jadi peringatkan pengguna.

**PKWTT:** strukturnya sama, tanpa tanggal berakhir dan tanpa kompensasi. Boleh memuat masa
percobaan paling lama 3 (tiga) bulan dengan upah tidak di bawah upah minimum.

## Surat Peringatan (SP1/SP2/SP3)

- Dasar: Pasal 154A ayat (1) huruf k UU 13/2003 (disisipkan UU 6/2023) dan Pasal 52 PP 35/2021.
- Peringatan diberikan **berturut-turut**. Masing-masing berlaku paling lama **6 (enam) bulan**,
  kecuali PK/PP/PKB menentukan lain.
- PK/PP/PKB dapat menetapkan pelanggaran yang langsung mendapat peringatan pertama dan terakhir.
- Struktur:
  1. kop;
  2. **SURAT PERINGATAN [PERTAMA/KEDUA/KETIGA]**, nomor;
  3. identitas pekerja (nama, nomor induk karyawan, jabatan, unit);
  4. uraian pelanggaran (tanggal, perbuatan, **pasal PK/PP/PKB yang dilanggar**);
  5. rujukan SP sebelumnya;
  6. masa berlaku "sejak ... sampai dengan ...";
  7. akibat bila mengulangi;
  8. tanda tangan pejabat berwenang;
  9. kolom "Diterima oleh" dengan tanda tangan dan tanggal.
- Cacat yang sering terjadi: melompati tingkat tanpa dasar PK/PP/PKB; SP2 terbit setelah SP1
  kedaluwarsa; tidak menyebut pasal yang dilanggar.

## Peraturan Perusahaan (singkat)

- Wajib bagi pengusaha dengan ≥10 pekerja yang belum memiliki PKB (Pasal 108 UU 13/2003).
- Berlaku setelah **disahkan** menteri/pejabat; berlaku paling lama 2 (dua) tahun.
- Skill boleh menyusun draf, tetapi **wajib menyampaikan bahwa PP harus diajukan untuk pengesahan**.
