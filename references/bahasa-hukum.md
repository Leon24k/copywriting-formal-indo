# Bahasa Hukum & Ejaan

Sumber (diverifikasi 2026-10-24):
- Lampiran II UU 12/2011 (peraturan.go.id/files/uu12-2011bt.pdf). "Butir" mengacu teks asli 2011;
  beberapa butir diubah/disisipkan UU 13/2022 dan teksnya belum terverifikasi.
- EYD V: Kep. Kepala Badan Bahasa 0424/I/BS.00.01/2022 (ejaan.kemendikdasmen.go.id).
- KBBI VI daring (kbbi.kemendikdasmen.go.id).

Domain lama `*.kemdikbud.go.id` sudah mati. Lampiran II wajib untuk peraturan dan keputusan
(Pasal 97 UU 12/2011). Untuk kontrak, Lampiran II adalah gaya rumah yang diikuti hampir semua
perjanjian yang baik.

## Pilihan kata (Lampiran II butir 255–270)

| Makna | Tulis | Jangan |
|---|---|---|
| batas jangka waktu | paling singkat / paling lama | minimal/maksimal, sekurang-kurangnya |
| tenggat | paling lambat / paling cepat | selambat-lambatnya |
| batas uang | paling sedikit / paling banyak | minimal/maksimal, sebanyak-banyaknya |
| batas jumlah nonuang | paling rendah / paling tinggi | |
| kumulatif / alternatif / keduanya | dan / atau / dan/atau (tanpa spasi) | "dan / atau", "dan atau" |
| kewajiban bersanksi | **wajib** | |
| syarat (tidak dipenuhi berarti tidak memperoleh sesuatu) | **harus** | |
| diskresi | **dapat** | |
| larangan | **dilarang** | |
| hak / kewenangan | berhak / berwenang | |
| tidak termasuk / termasuk | kecuali / selain | |
| syarat kausal / kausal + waktu / kemungkinan | jika / apabila / dalam hal | |
| memperluas / mempersempit | meliputi / tidak meliputi | |

Kaidah lain:
- Satu istilah untuk satu konsep. Jangan berganti antara gaji, upah, dan pendapatan (butir 250).
- Bentuk tunggal: "buku", bukan "buku-buku" (butir 243f).
- Istilah definisi, nama jabatan, dan nama lembaga ditulis berhuruf kapital secara konsisten
  (butir 243g, 108): Perjanjian, PARA PIHAK, Hari Kerja.
- Hindari kata kabur: "dll.", "dsb.", "dan lain-lain yang dianggap perlu" di klausul operatif.
- Menteri disebut fungsinya: "menteri yang menyelenggarakan urusan pemerintahan di bidang ..." (butir 252).
- Istilah asing: padanan Indonesia dulu, lalu istilah asing *miring* dalam kurung:
  penggabungan (*merger*) (butir 254). Nama diri asing (orang, lembaga, merek) tidak dimiringkan.

## Angka

| Jenis | Bentuk | Dasar |
|---|---|---|
| bilangan dalam naskah hukum | `30 (tiga puluh)` | butir 86; EYD V angka #11 |
| uang | `Rp500.000.000,00 (lima ratus juta rupiah)`: tanpa titik/spasi setelah Rp, sen `,00` | EYD V |
| persen | `5% (lima persen)`, `1‰ (satu permil)` | |
| tanggal (pembukaan akta/perjanjian) | `Sabtu, tanggal 24 (dua puluh empat) bulan Oktober tahun 2026 (dua ribu dua puluh enam)` | praktik; **pakai `terbilang.py tanggal`** |
| tanggal biasa | `24 Oktober 2026` (tanpa nol di depan, bulan dieja) | |
| ordinal | `ke-2` / `kedua` / `II` | EYD V tanda hubung #5 |
| awal kalimat | jangan diawali angka: "Sebanyak 2.500 ..." | |

EYD juga membolehkan bentuk "dua belas (12)". **Pilih satu bentuk dan konsisten**; konvensi
naskah hukum memakai angka dulu. Angka dan huruf wajib cocok; lint memeriksa ini otomatis.

## Pasal, ayat, rincian, rujukan

- "**Pasal**" berhuruf kapital, termasuk dalam rujukan. "ayat" dan "huruf" berhuruf kecil.
  Ayat ditulis `(1)` tanpa titik. Satu ayat = satu norma = satu kalimat (butir 79–84).
- Rincian (butir 87–95):
  - urutan tingkat: `a.` → `1.` → `a)` → `1)`, paling banyak 4 tingkat; di bawah ayat: ayat → huruf → angka;
  - setiap butir diawali huruf kecil dan diakhiri `;`; butir yang punya anak-butir diakhiri `:`;
  - "dan"/"atau"/"dan/atau" hanya setelah butir **kedua terakhir**: `a. ...; b. ...; dan c. ....`
- Rujukan (butir 271–281):
  - `sebagaimana dimaksud **dalam** Pasal 5 ayat (2) huruf a`; dalam pasal yang sama: `sebagaimana dimaksud **pada** ayat (1)`;
  - jangan menulis "ayat (1) Pasal ini", "tersebut di atas", atau "pasal yang terdahulu";
  - lebih dari dua berurutan: `Pasal 5 sampai dengan Pasal 9`; `huruf a sampai dengan huruf e`;
  - kata "huruf" diulang: `huruf a dan huruf b`;
  - rujukan umum: `sesuai dengan ketentuan peraturan perundang-undangan`;
  - "tanpa mengurangi" / "dengan tidak mengurangi" **dilarang** dalam peraturan/keputusan (butir 251);
    dalam kontrak boleh, tetapi rujukan langsung lebih baik.
- Definisi (butir 98–103):
  - peraturan: `Badan Pemeriksa Keuangan yang selanjutnya disingkat BPK adalah ....`;
  - kontrak: `..., selanjutnya disebut PIHAK PERTAMA.` (tanpa "sebagai");
  - setiap definisi bernomor, diawali kapital, diakhiri titik.
- Subjek norma pidana/umum: "**Setiap Orang**", bukan "barang siapa" (butir 119).

## Ejaan yang paling sering salah di dokumen hukum (EYD V + KBBI VI)

| Salah | Benar | Kaidah |
|---|---|---|
| di tanda tangani, menanda tangani | **ditandatangani, menandatangani, penandatanganan** | imbuhan awal + akhir → serangkai (EYD gabungan kata 3c) |
| bertandatangan, tandatangan | **bertanda tangan, tanda tangan** | satu imbuhan saja → terpisah (3d) |
| penandatangan (orang) | **penanda tangan** | tidak ada di KBBI; LKPP tetap memakai "Pejabat Penandatangan Kontrak" (istilah resmi) |
| kerjasama, tanggungjawab | **kerja sama, bekerja sama, tanggung jawab, bertanggung jawab, pertanggungjawaban** | 3a/3c/3d |
| dibawah, diatas, diantara, dihadapan, dimana | **di bawah, di atas, di antara, di hadapan, di mana** | kata depan |
| antar pihak, non aktif, pasca penandatanganan | **antarpihak, nonaktif, pascapenandatanganan**; tetapi **non-Indonesia** | bentuk terikat (1b) |
| materai, bermaterai | **meterai, bermeterai** | KBBI VI |
| Rp. 10.000,- | **Rp10.000,00** | EYD V |
| Kepada Yth.: | **Yth.** | "kepada" berlebihan; tanpa titik dua |
| s/d, a/n, u/p | **s.d., a.n., u.p.** | singkatan dua huruf |
| Jum'at | **Jumat** | |
| legalisir, notariil, akte | **legalisasi (melegalisasi), akta notaris/akta autentik, akta** | KBBI |
| merubah, mentaati, memperkerjakan, mengenyampingkan | **mengubah, menaati, mempekerjakan, mengesampingkan** | |
| otentik, hutang, ijin, resiko, praktek, analisa | **autentik, utang, izin, risiko, praktik, analisis** | KBBI VI |
| kadaluarsa, cidera janji | **kedaluwarsa, cedera janji** | |

Daftar lengkap yang dibaca mesin: `data/kata.tsv`.

**Baku, jangan "dikoreksi":** tak, besok, esok, detail, wanprestasi, sah.

**Istilah undang-undang mengalahkan KBBI** (butir 103: definisi harus sama dengan undang-undang):
- **Debitor/Kreditor** (UU 37/2004, UU Fidusia, UU Hak Tanggungan), walaupun KBBI memuat "debitur";
- **sertipikat** dalam hukum pertanahan (UUPA, PP 24/1997).

## Kapitalisasi (EYD V)

- Jabatan berkapital bila diikuti nama atau merujuk orang/instansi tertentu: "Direktur Utama PT X",
  "Gubernur Jawa Barat". Generik ditulis kecil: "seorang direktur".
- Setiap unsur nama dokumen/lembaga berkapital, kecuali kata tugas:
  "Kitab Undang-Undang Hukum Perdata", "Undang-Undang Nomor 40 Tahun 2007 tentang Perseroan Terbatas".
- "Undang-Undang" (kapital kedua unsur) sebagai nama; "peraturan perundang-undangan" (generik).
- Bapak/Ibu/Saudara berkapital sebagai sapaan atau acuan; "Anda" selalu berkapital.

## Frasa baku

| Keperluan | Frasa |
|---|---|
| kewenangan | `dalam hal ini bertindak dalam jabatannya selaku Direktur Utama, oleh karena itu sah bertindak untuk dan atas nama PT ...` |
| label pihak | `..., selanjutnya disebut PIHAK PERTAMA` / `secara bersama-sama selanjutnya disebut PARA PIHAK dan secara sendiri-sendiri disebut PIHAK` |
| premis | `PARA PIHAK terlebih dahulu menerangkan hal sebagai berikut:` |
| sepakat | `PARA PIHAK sepakat ...` (bukan "menyetujui untuk") |
| mulai | `terhitung sejak tanggal Perjanjian ini ditandatangani` |
| lampiran | `... merupakan bagian yang tidak terpisahkan dari Perjanjian ini` |
| penutup | `dibuat dalam rangkap 2 (dua) asli, masing-masing bermeterai cukup dan mempunyai kekuatan hukum yang sama` |
| pengesampingan | `tanpa mengesampingkan` (bukan "mengenyampingkan") |
| surat | `Dengan hormat,` ... `Atas perhatian Bapak/Ibu, kami mengucapkan terima kasih.` / `Hormat kami,` |
| pernyataan | `Demikian surat pernyataan ini saya buat dengan sebenarnya ...` (bukan "sebenar-benarnya") |

Pleonasme yang dihindari:
- "adalah merupakan";
- "terlampir bersama ini";
- "turun ke bawah", "naik ke atas", "maju ke depan";
- "agar supaya", "para hadirin", "saling bantu-membantu".
