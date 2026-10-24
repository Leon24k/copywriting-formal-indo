# Perjanjian: Kontrak Umum, PKS, NDA, MoU, Addendum, Perjanjian Konsumen

Template:
- `templates/perjanjian-kerja-sama.md`: kerangka lengkap, dipakai juga untuk perjanjian jasa/jual beli/B2B
- `templates/nda.md`
- `templates/nota-kesepahaman.md`
- `templates/addendum.md`
- `templates/perjanjian-utang-piutang.md`
- `templates/perjanjian-sewa-rumah.md`
- `templates/perjanjian-jual-beli-kendaraan.md`

Profil: `kontrak`, dengan `paraf: PIHAK PERTAMA, PIHAK KEDUA`.

## Dasar hukum inti (KUHPerdata Buku III)

| Pasal | Isi | Akibat untuk penyusunan |
|---|---|---|
| 1320 | sepakat, cakap, hal tertentu, sebab halal | Gagal unsur 1–2 (subjektif): **dapat dibatalkan**. Gagal unsur 3–4 (objektif): **batal demi hukum** |
| 1330, 330 | ketidakcakapan; kedewasaan | Praktik mutakhir: 18 tahun atau sudah menikah (UU Perkawinan, UUJN, SEMA 7/2012); sebagian pengadilan masih memakai 21. Untuk pihak berusia 18–20 tahun, catat risikonya |
| 1335, 1337 | sebab terlarang | dasar pembatalan dalam kasus bahasa (Nine AM) |
| 1338 | mengikat sebagai undang-undang; tidak dapat ditarik kembali sepihak; iktikad baik | hak pengakhiran sepihak harus diatur tegas |
| 1238 | lalai karena somasi atau **karena lewatnya waktu yang diperjanjikan** | tulis "... lalai cukup dengan lewatnya waktu" agar tidak perlu somasi |
| 1243–1252 | ganti rugi: biaya, rugi, bunga; yang dapat diduga; akibat langsung | **1249: ganti rugi yang ditentukan dalam perjanjian mengikat hakim** |
| 1244–1245 | keadaan memaksa | undang-undang tidak memberi daftar, jadi perjanjian wajib mendefinisikannya |
| 1266–1267 | pembatalan wajib dimintakan ke pengadilan | umumnya dikesampingkan; **kesampingkan keduanya**, bukan 1266 saja |
| 1304–1312 | janji denda | 1307: denda mengganti ganti rugi kecuali denda keterlambatan; **1309: hakim dapat mengurangi denda** |
| 1342–1351 | penafsiran | **1349: keraguan ditafsirkan merugikan pihak yang meminta diperjanjikan** (*contra proferentem*) |

Dasar lain:
- Bahasa (UU 24/2009, SEMA 3/2023), meterai, tanda tangan elektronik: lihat `references/wajib-notaris-meterai.md`.
- **Kewenangan penanda tangan PT** (UU 40/2007):
  - Pasal 98: direksi mewakili; tiap anggota berwenang kecuali anggaran dasar menentukan lain.
  - Pasal 99: tidak boleh ada benturan kepentingan.
  - Pasal 102: menjaminkan/mengalihkan >50% kekayaan bersih memerlukan RUPS.
  - Pasal 103: kuasa tertulis.
  - Pasal 117: persetujuan komisaris. Tanpa persetujuan, perbuatan tetap mengikat bila pihak lawan beriktikad baik.
- **Pemda**:
  - Permendagri 22/2020;
  - Kesepakatan Bersama (umum) ditandatangani kepala daerah;
  - PKS (memuat hak dan kewajiban) ditandatangani pejabat dengan **surat kuasa khusus kepala daerah** (Pasal 43–44);
  - label pihak **PIHAK KESATU**;
  - lambang daerah pemrakarsa di kanan;
  - minimal klausul: Pasal 41.
- **Pengadaan pemerintah**:
  - Perpres 16/2018 jo. 12/2021 jo. 46/2025 dan model dokumen LKPP;
  - Surat Perjanjian + SSUK/SSKK dengan hierarki dokumen;
  - denda keterlambatan 1‰ per hari (Pasal 79 ayat (4)).
- **Konsumen (B2C)**: Pasal 18 UU 8/1999 melarang klausula baku tertentu, dan klausul tersebut **batal demi hukum**. Yang dilarang:
  - mengalihkan tanggung jawab;
  - menolak pengembalian barang/uang;
  - kuasa sepihak atas barang angsuran;
  - tunduk pada aturan baru yang dibuat sepihak;
  - letak/huruf yang sulit dibaca.
- **Forum**: Pasal 3 dan 11 UU 30/1999 (arbitrase meniadakan kewenangan PN); Pasal 118 ayat (4) HIR (domisili pilihan).

## Struktur kanonik (urut)

1. **Judul** kapital, tengah:
   ```
   PERJANJIAN KERJA SAMA
   ANTARA
   [PIHAK A]
   DAN
   [PIHAK B]
   TENTANG
   [OBJEK]
   ```
2. **Nomor**: satu baris per pihak bila tiap pihak memberi nomor.
3. **Kepala**:
   `Pada hari ini, [Sabtu], tanggal [24 (dua puluh empat)] bulan [Oktober] tahun [2026 (dua ribu dua puluh enam)], bertempat di [kota], yang bertanda tangan di bawah ini:`
   Pakai `scripts/terbilang.py tanggal`. Hari **dihitung**, jangan ditebak.
4. **Komparisi**, dengan rantai kewenangan lengkap:
   - PT: nama, jabatan, PT, "suatu perseroan terbatas yang didirikan berdasarkan hukum Negara
     Republik Indonesia", kedudukan, alamat, akta pendirian + SK pengesahan, perubahan anggaran
     dasar terakhir + penerimaan pemberitahuan, "dalam hal ini bertindak dalam jabatannya tersebut
     berdasarkan Pasal .. Anggaran Dasar [dan telah memperoleh persetujuan Dewan Komisaris
     berdasarkan ..], oleh karena itu sah bertindak untuk dan atas nama PT ..", **selanjutnya
     disebut PIHAK PERTAMA**.
   - Kuasa: tambahkan "berdasarkan Surat Kuasa Direksi Nomor .. tanggal ..".
   - Pejabat pemerintah: SK pengangkatan atau surat kuasa khusus kepala daerah.
   - Perorangan: nama, NIK, tempat/tanggal lahir, pekerjaan, alamat sesuai KTP. Persetujuan
     suami/istri bila objeknya harta bersama.
   - Penutup komparisi: `PIHAK PERTAMA dan PIHAK KEDUA secara bersama-sama selanjutnya disebut
     PARA PIHAK dan secara sendiri-sendiri disebut PIHAK.`
5. **Premis**:
   - dibuka `PARA PIHAK terlebih dahulu menerangkan hal-hal sebagai berikut:`, lalu `a. bahwa ...;`;
   - ditutup `Berdasarkan hal-hal tersebut, PARA PIHAK sepakat membuat Perjanjian ... dengan ketentuan sebagai berikut:`;
   - opsional (model LKPP): pernyataan bahwa para pihak telah membaca, memahami, berkesempatan
     berkonsultasi dengan penasihat hukum, dan berwenang menandatangani.
6. **Pasal-pasal** (Pasal N + judul kapital; ayat `(1)`; rincian `a.` → `1.` → `a)` → `1)`):
   1. Definisi: "Dalam Perjanjian ini yang dimaksud dengan: 1. ... adalah ...."
   2. Maksud dan Tujuan
   3. Ruang Lingkup ("meliputi: a. ...; b. ...; dan c. ....")
   4. Pelaksanaan (narahubung, rencana kerja, perjanjian pelaksanaan bila perjanjian payung)
   5. Jangka Waktu: tanggal mulai dan berakhir **yang cocok dengan lamanya**; perpanjangan tertulis paling lambat N sebelum berakhir
   6. Hak dan Kewajiban: "berkewajiban/wajib" untuk kewajiban, "berhak" untuk hak
   7. Nilai, Cara Pembayaran, dan Pajak: termasuk/tidak termasuk PPN; pemotongan PPh; rekening; dokumen tagihan; tenggat
   8. Pernyataan dan Jaminan (kewenangan, izin, kepemilikan objek, tidak bertentangan dengan anggaran dasar)
   9. Kerahasiaan (definisi, pengecualian, masa berlaku setelah berakhir)
   10. Hak Kekayaan Intelektual (HKI bawaan vs hasil; lisensi; publikasi)
   11. Pelindungan Data Pribadi bila ada data pribadi (UU 27/2022)
   12. Wanprestasi, Denda, dan Ganti Rugi:
       - tarif, dasar perhitungan, **batas maksimum**;
       - apakah denda mengganti ganti rugi (Pasal 1307);
       - batas tanggung jawab;
       - kompensasi/set-off.
   13. Keadaan Kahar:
       - definisi (di luar kendali, tidak dapat diduga);
       - daftar "termasuk namun tidak terbatas pada";
       - pemberitahuan tertulis paling lambat N hari + bukti dari instansi berwenang;
       - akibat bila terlambat memberitahu;
       - penangguhan kewajiban;
       - pengakhiran bila berlangsung > N hari.
   14. Pengakhiran:
       - karena jangka waktu, kesepakatan, wanprestasi setelah peringatan tertulis + masa perbaikan, atau kepailitan;
       - kewajiban yang telah timbul tetap berlaku;
       - `PARA PIHAK sepakat mengesampingkan ketentuan Pasal 1266 dan Pasal 1267 Kitab
         Undang-Undang Hukum Perdata sepanjang mengenai diperlukannya putusan pengadilan untuk
         mengakhiri Perjanjian ini.`
   15. Penyelesaian Perselisihan:
       - musyawarah N hari, lalu **SATU** forum: Pengadilan Negeri [nama] **atau** arbitrase;
       - **jangan dua-duanya**;
       - BANI harus disebut jelas; ada dualisme kelembagaan sejak 2016. Sebut alamat/lembaganya,
         tempat, bahasa, dan jumlah arbiter.
   16. Hukum yang Berlaku dan Bahasa
   17. Pemberitahuan:
       - alamat, u.p., surel;
       - kapan dianggap diterima (langsung/surel: hari yang sama; pos: hari ke-N);
       - perubahan alamat diberitahukan paling lambat 7 hari.
   18. Ketentuan Lain-lain:
       - keterpisahan;
       - larangan pengalihan tanpa persetujuan;
       - perubahan hanya dengan addendum tertulis;
       - keseluruhan perjanjian;
       - tidak ada pengesampingan hak;
       - pergantian pejabat tidak mengakhiri perjanjian;
       - lampiran merupakan bagian tidak terpisahkan, beserta urutan prioritas dokumen.
   19. Penutup:
       `Demikian Perjanjian ini dibuat dan ditandatangani di [kota] pada hari dan tanggal
       sebagaimana disebutkan pada awal Perjanjian ini, dalam rangkap 2 (dua) asli, masing-masing
       bermeterai cukup dan mempunyai kekuatan hukum yang sama, satu untuk masing-masing PIHAK.`
       Untuk tanda tangan elektronik: "... ditandatangani secara elektronik menggunakan tanda tangan
       elektronik tersertifikasi dan dibubuhi meterai elektronik".
7. **Tanda tangan** (`::: ttd`):
   - nama pihak dan jabatan;
   - `[meterai]` di atas nama;
   - nama penanda tangan (pemerintah: tanpa gelar);
   - jabatan, cap;
   - saksi opsional (2 orang);
   - **paraf setiap halaman** (`paraf:` di frontmatter).
8. **Lampiran**: berjudul nomor perjanjian, dirujuk di batang tubuh.

## MoU / Nota Kesepahaman / Kesepakatan Bersama

- Isi bersifat **umum**: maksud, ruang lingkup, rencana tindak lanjut dalam PKS, jangka waktu,
  pembiayaan masing-masing, korespondensi, penutup. **Tanpa** hak-kewajiban rinci, denda, atau
  forum sengketa (Permendagri 22/2020 Pasal 40 vs 41).
- Kekuatan mengikat ditentukan **isi**, bukan judul. MoU yang memenuhi Pasal 1320 dan memuat janji
  konkret dapat mengikat.
- Bila tidak dimaksudkan mengikat, nyatakan tegas: "Nota Kesepahaman ini tidak menimbulkan
  akibat hukum dan kewajiban keuangan bagi PARA PIHAK, kecuali ketentuan mengenai kerahasiaan
  dan hukum yang berlaku."
- MoU tetap wajib berbahasa Indonesia (Pasal 31 UU 24/2009 menyebut nota kesepahaman).
- Pakai PKS/kontrak bila ada serahan, pembayaran, HKI, data, sanksi, atau eksklusivitas.

## NDA

- Untuk NDA timbal balik, label fungsional lebih jelas: **Pihak yang Mengungkapkan / Pihak yang
  Menerima**.
- Unsur:
  - definisi Informasi Rahasia (termasuk yang disampaikan lisan, lalu dikonfirmasi tertulis dalam N hari);
  - pengecualian: sudah publik, sudah diketahui, diperoleh sah dari pihak ketiga, dikembangkan mandiri, diwajibkan hukum/pengadilan dengan pemberitahuan;
  - tujuan penggunaan terbatas;
  - *need-to-know* + kewajiban serupa bagi karyawan/penasihat;
  - standar kehati-hatian;
  - pengembalian/pemusnahan;
  - tidak ada lisensi HKI;
  - jangka waktu perjanjian + masa kerahasiaan setelah berakhir;
  - ganti rugi + perintah pengadilan;
  - pelindungan data pribadi;
  - hukum, forum, bahasa.

## Addendum

- Judul: `ADDENDUM [PERTAMA] TERHADAP PERJANJIAN ... NOMOR ... TANGGAL ...`
- Komparisi identik dengan perjanjian induk; premis merujuk perjanjian induk dan addendum sebelumnya.
- Rumus perubahan: `Ketentuan Pasal 5 ayat (1) diubah sehingga berbunyi sebagai berikut:`;
  penambahan: `Di antara Pasal 7 dan Pasal 8 disisipkan 1 (satu) pasal, yakni Pasal 7A, sehingga berbunyi ...`.
- Tambahkan: "Ketentuan lain dalam Perjanjian yang tidak diubah dalam Addendum ini tetap berlaku
  dan mengikat PARA PIHAK"; "Addendum ini merupakan bagian yang tidak terpisahkan dari Perjanjian".
- Cantumkan tanggal berlaku. Addendum adalah dokumen baru, jadi bermeterai lagi.
- Hal di luar objek perjanjian induk dituangkan dalam perjanjian baru, bukan addendum.

## Perjanjian konsumen/perorangan

- **Utang piutang**:
  - akta di bawah tangan sah tetapi **tidak eksekutorial**; hanya grosse akta pengakuan utang notaris yang eksekutorial;
  - jumlah ditulis angka + huruf;
  - jadwal angsuran memakai `::: tabel`;
  - bunga/denda wajar;
  - jaminan: akta di bawah tangan **tidak dapat** melahirkan fidusia/hak tanggungan, jadi peringatkan pengguna;
  - 2 saksi;
  - persetujuan pasangan bila menyangkut harta bersama;
  - kuitansi > Rp5.000.000 bermeterai.
- **Sewa rumah** (Pasal 1548 dst. KUHPerdata; **PP 44/1994 sudah dicabut**, jangan dikutip):
  - objek (alamat, sertifikat, PBG/IMB, daftar inventaris);
  - harga, cara bayar;
  - jangka waktu, uang jaminan;
  - peruntukan;
  - **larangan mengulangsewakan tanpa izin tertulis**;
  - perbaikan kecil oleh penyewa, struktural oleh pemilik;
  - utilitas dan PBB;
  - pemeriksaan;
  - pengakhiran dini;
  - pengosongan;
  - jual beli tidak memutus sewa (Pasal 1576 KUHPerdata).
  - **Jangan** memberi kuasa tidak dapat ditarik kembali untuk mengosongkan atau mengeluarkan
    barang penyewa (main hakim sendiri).
- **Jual beli kendaraan bekas**:
  - data kendaraan (merek/tipe, tahun, warna, nomor polisi, nomor rangka, nomor mesin, nomor BPKB, nama di STNK);
  - harga dan pembayaran;
  - penyerahan unit, kunci, dokumen;
  - jaminan penjual: milik sendiri, **bebas fidusia/leasing**, tidak dalam sengketa, pajak lunas s.d. tanggal;
  - peralihan risiko;
  - kewajiban balik nama oleh pembeli dalam N hari;
  - lapor jual/blokir oleh penjual di Samsat (prosedur bervariasi per daerah).
  - Kendaraan yang masih dibebani fidusia tidak boleh dijual tanpa persetujuan tertulis
    penerima fidusia (UU 42/1999).

## Cacat yang ditemukan pada 8 perjanjian nyata (dan pemeriksa lint-nya)

| Cacat | Contoh | Lint |
|---|---|---|
| Rujukan pasal/ayat salah setelah penomoran ulang | "jangka waktu sebagaimana dimaksud dalam Pasal 8", padahal ada di Pasal 6 | PASAL (sebagian) + periksa manual |
| Pasal ganda/loncat | Pasal 5 dua kali, lalu langsung Pasal 8 | PASAL |
| Label pihak campur | PIHAK PERTAMA di batang tubuh, PIHAK KESATU di tanda tangan | ISTILAH |
| Jangka waktu tidak cocok | "3 (tiga) tahun ... 5 Maret 2024 s.d. 3 Maret 2027" | manual |
| Tenggat pemberitahuan bertentangan | 7 hari di satu pasal, 3 bulan di pasal lain | manual |
| Keadaan kahar dipakai tapi tidak didefinisikan / tidak ada sama sekali | | KONTRAK |
| Tidak ada forum sengketa / tidak ada hukum yang berlaku | sengketa hanya "musyawarah" | KONTRAK |
| Denda tanpa batas / berbunga majemuk / hanya sepihak | 2% per bulan + denda bulan sebelumnya | KONTRAK |
| Komparisi tanpa dasar kewenangan | hanya nama + jabatan | manual (checklist) |
| Mengesampingkan 1266 saja | | KONTRAK |
| Kuasa tidak dapat ditarik kembali untuk mengosongkan objek sewa | | manual |
| Klausul bahasa yang saling bertentangan | | manual |
| "bermaterai", "dua (2) rangkap" | | KATA |
| Penutup "rangkap 2 asli bermeterai" pada dokumen bertanda tangan elektronik | | manual |
