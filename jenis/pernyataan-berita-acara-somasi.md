# Surat Pernyataan, Berita Acara, Somasi

Template:
- `templates/surat-pernyataan.md`
- `templates/berita-acara-serah-terima.md`
- `templates/somasi.md`

Profil naskah: `kontrak`. Somasi dan berita acara instansi yang memakai kop boleh memakai `dinas`.

## Surat Pernyataan (sepihak)

- Kekuatan bukti: akta di bawah tangan (Pasal 1874–1875 KUHPerdata).
- Bea meterai: objek bea meterai (Pasal 3 ayat (2) huruf a UU 10/2020); yang membayar adalah **penerima** surat (Pasal 9).
- **Pernyataan utang sepihak** wajib memenuhi Pasal 1878 KUHPerdata:
  - seluruhnya ditulis tangan oleh penanda tangan; **atau**
  - di atas tanda tangan ditulis tangan "setuju untuk sejumlah Rp... (... rupiah)".
  - Tanpa itu, surat hanya menjadi permulaan bukti tertulis.
  - Bila jumlah berbeda, yang berlaku jumlah terkecil (Pasal 1879).
  - Di naskah, sisakan baris kosong untuk tulisan tangan tersebut.
- Struktur:
  1. **SURAT PERNYATAAN** (nomor opsional).
  2. "Saya yang bertanda tangan di bawah ini:", lalu identitas (`::: label`).
  3. "dengan ini menyatakan dengan sesungguhnya bahwa:", lalu butir pernyataan bernomor.
  4. Konsekuensi: "Apabila di kemudian hari pernyataan ini terbukti tidak benar, saya bersedia ..."
  5. Penutup: "Demikian surat pernyataan ini saya buat dengan sebenarnya, dalam keadaan sadar dan
     tanpa paksaan dari pihak mana pun, untuk dipergunakan sebagaimana mestinya."
     Hindari "sebenar-benarnya" yang berlebihan; lihat data/kata.tsv.
  6. Tempat, tanggal; "Yang membuat pernyataan," + `[meterai]`. Opsional: saksi, "Mengetahui" (RT/RW/lurah/atasan).
- **Surat pernyataan bersama** yang melahirkan kewajiban timbal balik pada hakikatnya adalah
  perjanjian. Susun sebagai perjanjian (`jenis/kontrak.md`) dan beri meterai pada salinan tiap pihak.

## Surat Keterangan

- Diterbitkan oleh **pejabat/instansi yang berwenang atas fakta itu**, bukan oleh orang yang diterangkan.
- Struktur:
  1. kop;
  2. **SURAT KETERANGAN**, Nomor;
  3. "Yang bertanda tangan di bawah ini:" (nama, jabatan, instansi);
  4. "dengan ini menerangkan bahwa:", lalu identitas yang diterangkan;
  5. "adalah benar ..." (fakta);
  6. "Surat keterangan ini dibuat untuk ...";
  7. tanda tangan, nama, NIP/jabatan, cap.
- Profil `dinas` jika dari instansi; lihat juga `jenis/keputusan-naskah-dinas.md`.

## Berita Acara

Kegunaan: serah terima barang/pekerjaan/jabatan, rapat, pemeriksaan pekerjaan.

- Pengadaan pemerintah:
  - Pasal 57 Perpres 16/2018 (diubah Perpres 12/2021 dan Perpres 46/2025): setelah pekerjaan
    100%, penyedia mengajukan serah terima; PPK memeriksa; **PPK dan penyedia** menandatangani
    Berita Acara Serah Terima (BAST).
  - Berita Acara Pemeriksaan (BAP) mendahului BAST.
- Struktur BAST:
  1. kop; **BERITA ACARA SERAH TERIMA [BARANG/PEKERJAAN/JABATAN]**; Nomor.
  2. "Pada hari ini, [hari], tanggal [..] bulan [..] tahun [..] ([huruf]), bertempat di [..],
     kami yang bertanda tangan di bawah ini:" (pakai `terbilang.py tanggal`; lint memeriksa hari).
  3. Para pihak:
     - 1\. [identitas, jabatan], selanjutnya disebut PIHAK PERTAMA (yang menyerahkan);
     - 2\. [identitas], selanjutnya disebut PIHAK KEDUA (yang menerima).
  4. Dasar: "Berdasarkan [Kontrak/SPK Nomor .. tanggal ..] / [Keputusan ... Nomor ..]".
  5. "PIHAK PERTAMA menyerahkan kepada PIHAK KEDUA dan PIHAK KEDUA menyatakan telah menerima
     dari PIHAK PERTAMA ... sebagaimana tercantum dalam tabel berikut/Lampiran":
     `::: tabel` dengan kolom No. | Uraian | Spesifikasi | Jumlah | Satuan | Kondisi | Keterangan.
  6. Kondisi barang ("dalam keadaan baik dan lengkap"), peralihan tanggung jawab sejak
     penandatanganan, masa pemeliharaan (pekerjaan konstruksi), catatan kekurangan.
  7. "Demikian Berita Acara ini dibuat dalam rangkap [..] untuk dipergunakan sebagaimana mestinya."
  8. Tanda tangan: Yang Menyerahkan | Yang Menerima; "Mengetahui" atasan; saksi bila perlu.
- Berita Acara Rapat memuat:
  - hari, tanggal, waktu, tempat;
  - pimpinan dan notulis rapat;
  - peserta (daftar hadir dilampirkan) dan agenda;
  - pembahasan per agenda;
  - keputusan bernomor;
  - waktu penutupan;
  - tanda tangan pimpinan dan notulis.
- Serah terima jabatan: lampirkan memori serah terima, daftar dokumen, aset, dan pekerjaan yang belum selesai.
- Cacat umum:
  - hari tidak sesuai tanggal;
  - penanda tangan tidak berwenang;
  - BAST padahal pekerjaan belum 100% (kecuali serah terima sebagian diatur kontrak);
  - tidak ada daftar barang.

## Somasi (teguran hukum)

- Dasar:
  - Pasal 1238 KUHPerdata: debitur lalai setelah dinyatakan lalai dengan surat perintah atau akta
    sejenis, atau demi perikatannya sendiri bila lewat waktu yang ditentukan.
  - Pasal 1243: ganti rugi baru dapat dituntut setelah debitur dinyatakan lalai.
- **Tidak ada kewajiban hukum tiga kali somasi.** Itu hanya kebiasaan. Satu somasi yang jelas sudah cukup.
- Unsur:
  1. identitas penerima;
  2. identitas pengirim (atau kuasa hukum + rujukan surat kuasa khusus);
  3. duduk perkara (perjanjian, kewajiban, pelanggaran);
  4. dasar hukum (pasal perjanjian; Pasal 1238/1243 KUHPerdata);
  5. tuntutan yang jelas;
  6. tenggat yang wajar, misalnya "paling lambat 7 (tujuh) hari kalender sejak tanggal surat ini";
  7. langkah hukum bila diabaikan;
  8. tanda tangan.
- Struktur surat:
  - kop;
  - Nomor/Lampiran/Hal (`::: label`), dengan Hal: "Somasi" atau "Teguran Hukum (Pertama/Terakhir)";
  - tempat, tanggal (`-> ...`);
  - "Yth. [nama]" + alamat (**bukan** "Kepada Yth.");
  - "Dengan hormat,";
  - isi bernomor;
  - penutup;
  - tanda tangan;
  - tembusan.
- Nada tegas dan faktual. **Jangan** memuat tuduhan yang tidak dapat dibuktikan, penghinaan, atau
  ancaman pidana tanpa dasar; ada risiko pencemaran nama baik (KUHP, UU ITE).
- Pengiriman: pos tercatat/kurir dengan tanda terima, atau diserahkan langsung dengan tanda terima.
  Simpan bukti; somasi dipakai sebagai bukti di persidangan.
