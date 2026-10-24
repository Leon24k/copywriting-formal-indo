# Gaya Formal: Kalimat Efektif, Kata Modal, Istilah Teknis

Berlaku untuk **semua** dokumen. Kaidah khusus naskah hukum ada di `references/bahasa-hukum.md`.

Sumber (24 Oktober 2026):
- EYD V (ejaan.kemendikdasmen.go.id);
- PASTI Badan Bahasa (pasti.kemendikdasmen.go.id) untuk padanan istilah;
- BSN PSN 08 untuk kata modal;
- ISO/IEC/IEEE 29148:2018 untuk kualitas kebutuhan.

Label: **[Praktik]** = pedoman penyuntingan yang lazim, tanpa sumber resmi.

## 1. Kalimat efektif

| Prinsip | Artinya | Salah → Benar |
|---|---|---|
| Kesatuan | satu kalimat satu gagasan; satu kebutuhan satu pernyataan | pecah kalimat >35 kata yang memuat dua gagasan |
| Kepaduan | jangan ada preposisi di depan subjek | "Dalam dokumen ini membahas ..." → "Dokumen ini membahas ..." |
| Kesejajaran | butir daftar sebentuk (semua verba atau semua nomina) | "pembelian, menyusun, pengaturan" → "membeli, menyusun, mengatur" |
| Kehematan | tanpa pleonasme dan pengulangan subjek | lihat §2 |
| Kecermatan | tanpa makna ganda | "data pengguna baru yang aktif" → tegaskan mana yang baru/aktif |
| Kelogisan | pernyataan harus benar secara harfiah | "Server mati" → "Server tidak dapat diakses" |

Pola dasar: **subjek + predikat + objek + keterangan**. Pelaku disebut. Kalimat pasif boleh,
tetapi untuk langkah wajib dan kebutuhan, **pelaku wajib jelas**:
"Notifikasi dikirimkan" → "Sistem harus mengirim notifikasi ...".

## 2. Kehematan: nominalisasi dan pleonasme [Praktik]

| Hindari | Tulis |
|---|---|
| melakukan pengecekan / pemeriksaan | memeriksa |
| melakukan backup / pencadangan | mencadangkan |
| melakukan instalasi / *update* / analisis | memasang, memperbarui, menganalisis |
| dilakukan pengujian terhadap X | X diuji |
| melakukan koordinasi dengan | berkoordinasi dengan |
| adalah merupakan | adalah / merupakan |
| agar supaya; demi untuk; dalam rangka untuk | agar / supaya / untuk |
| sangat ... sekali | sangat ... / ... sekali |
| para pengguna-pengguna | para pengguna |
| disebabkan karena | disebabkan oleh / karena |
| berdasarkan atas / berdasarkan pada | berdasarkan |
| sejak dari | sejak / dari |
| mulai dari ... hingga ... | dari ... hingga/sampai dengan ... |
| antara lain ..., dan lain-lain | antara lain ... (tanpa "dll."); daftar lengkap → tanpa "antara lain" |
| seperti ..., dan sebagainya | seperti ... |
| yang mana | yang (atau hapus) |
| di mana (sebagai penghubung) | yang / tempat / ketika, atau pecah kalimat |
| daripada (bukan perbandingan) | hapus: "tujuan daripada sistem" → "tujuan sistem" |
| terdiri dari | terdiri atas (dipakai Badan Bahasa; sebagian ahli membolehkan "dari") |
| Bagi pengguna untuk mengisi ... (tanpa subjek) | Pengguna harus mengisi ... |

**Kalke bahasa Inggris:**
- memainkan peran → berperan;
- mengambil tempat → berlangsung;
- di akhir hari → pada akhirnya;
- membuat keputusan → memutuskan;
- mengenerate/mengupdate/me-review → menghasilkan, memperbarui, meninjau. Bila istilah asing
  dipertahankan, tulis dengan tanda hubung: mem-*review* (EYD tanda hubung #7).

## 3. Kata modal

| Fungsi | Spesifikasi teknis, SOP (BSN PSN 08) | Peraturan, kebijakan, kontrak (Lampiran II) |
|---|---|---|
| kewajiban/persyaratan | **harus** | **wajib** (bersanksi) / harus (syarat) |
| larangan | **tidak boleh** (BSN: "harus tidak") | **dilarang** |
| rekomendasi | **sebaiknya** / sebaiknya tidak | — |
| izin | **boleh** / tidak perlu | **dapat** |
| kemampuan | **dapat** / tidak dapat | — |

- Di spesifikasi teknis, **"akan" bukan kebutuhan**. "Sistem akan menampilkan ..." → "Sistem harus menampilkan ...".
- BSN: jangan memakai "wajib" sebagai pengganti "harus" di standar/spesifikasi, supaya tidak
  tertukar dengan kewajiban hukum. Di kebijakan bank yang menjalankan POJK, "wajib" lazim dan boleh.
- Jangan mempertukarkan "boleh" (izin) dengan "dapat" (kemampuan).
- Huruf kapital ala RFC 2119 ("HARUS") bukan praktik Indonesia.
- Langkah prosedur memakai kata kerja aktif tanpa subjek ("Memeriksa ...") atau kalimat perintah
  ("Periksa ..."). Pilih satu gaya per dokumen.

## 4. Kata yang tidak terukur (dilarang dalam kebutuhan dan prosedur)

Kata-kata ini harus diganti angka dan kondisi ukur (ISO/IEC/IEEE 29148 §5.2.7):
- cepat, mudah, ramah pengguna (*user friendly*), optimal, efisien, memadai, signifikan,
  sebisa mungkin, jika memungkinkan, dan lain-lain;
- tanpa batas: selalu, tidak pernah, semua, seluruhnya.

"Sistem tidak pernah gagal" → "Ketersediaan sistem paling sedikit 99,5% per bulan di luar jendela
pemeliharaan terjadwal."

## 5. Istilah teknis dan bahasa asing

Prinsip: **baku, bukan kaku.** Tulis seperti praktisi TI senior di bank menulis SOP, bukan seperti
kamus. Pembaca harus langsung paham tanpa menerjemahkan balik ke bahasa Inggris.

Aturan:
1. Pakai istilah yang **dipakai sehari-hari oleh pembaca dokumen**. Istilah asing yang sudah umum
   di industri (*backup*, *restore*, *server*, *deploy*, *dashboard*) tetap dipakai, dicetak
   *miring* sesuai EYD.
2. Pakai padanan Indonesia hanya bila padanan itu memang lazim dan tidak terasa dipaksakan:
   pengguna, kata sandi, unduh, unggah, berkas, tautan, jaringan, pemantauan, pembaruan, basis data.
3. **Jangan memaksakan padanan purist** yang jarang dipakai praktisi: rekam cadang, peladen, surel,
   penyeimbang beban, tembolok, galat, pangkalan data, tembok api, penggelaran, gugus. Pengecualian:
   gaya rumah pembaca memang memakainya, atau dokumen mengutip istilah regulasi secara langsung.
4. Pola "padanan (*istilah asing*)" hanya untuk pembaca nonteknis (mis. kebijakan untuk Direksi).
   Jangan dipakai berulang di dokumen teknis.
5. **Tidak dimiringkan**:
   - nama diri, produk, merek (PostgreSQL, Kubernetes, Microsoft Word);
   - singkatan (API, DRC);
   - kode, perintah, nama berkas, yang ditulis `` `kode` ``.
6. Satu istilah dipakai konsisten. Jangan berganti antara pengguna, *user*, dan pemakai.
7. Judul bagian berbahasa Indonesia bila padanannya wajar: "Kebutuhan Nonfungsional", bukan
   "Non Functional Requirement".

| Asing | Tulis dalam dokumen | Hindari (terasa kaku) |
|---|---|---|
| backup / restore | *backup*, *restore*; verba: menjalankan *backup*, memulihkan data | rekam cadang, pulih cadang |
| recovery; disaster recovery | pemulihan; pemulihan bencana (*disaster recovery*) | — |
| server / client | *server* atau server (tegak, sudah lazim) / klien | peladen |
| database | basis data atau *database*. Pilih satu | pangkalan data |
| download / upload | unduh / unggah | — |
| link | tautan | — |
| update / upgrade | pembaruan, memperbarui / *upgrade*, peningkatan versi | pemutakhiran |
| user, username, password | pengguna, nama pengguna, kata sandi | — |
| login / logout | *login* / *logout*, atau masuk / keluar | log masuk, log keluar |
| file / folder / directory | berkas / folder / direktori | — |
| email | *email* atau surat elektronik | pos-el, surel (kecuali gaya rumah) |
| website / browser | situs web / *browser* | peramban |
| software / hardware | perangkat lunak / perangkat keras | — |
| network / bandwidth | jaringan / *bandwidth* | lebar pita |
| deploy, deployment | *deploy*, *deployment*, penerapan | penggelaran |
| release / patch / bug | rilis / *patch* / *bug* | kutu |
| error | kesalahan, *error* | galat |
| troubleshooting | *troubleshooting*, pemecahan masalah | — |
| requirement | kebutuhan (tradisi SKPL) atau persyaratan. Pilih satu | — |
| stakeholder / review / checklist | pemangku kepentingan / tinjauan, *review* / daftar periksa, *checklist* | telaah |
| timeline / deadline / scope | jadwal / tenggat / ruang lingkup | lini masa |
| use case / UAT | *use case* / uji penerimaan pengguna (UAT) | — |
| encryption / firewall | enkripsi / *firewall* | tembok api |
| cloud / storage | *cloud*, komputasi awan / *storage*, penyimpanan | penyimpan |
| scheduler / job | *scheduler* / *job* | penjadwal, kerja |
| interface / dashboard / template | antarmuka / *dashboard* / templat | dasbor (boleh, belum umum) |
| input / output / default / setting | masukan / keluaran / bawaan, *default* / pengaturan | — |
| install / monitoring / maintenance | memasang, instalasi / pemantauan / pemeliharaan | — |
| downtime / rollback / snapshot | *downtime* / *rollback* / *snapshot* | waktu henti (boleh, kurang umum) |
| replication / cluster / failover | replikasi / *cluster* / *failover* | gugus |
| load balancer | *load balancer* | penyeimbang beban |
| API / endpoint / payload / token | API / *endpoint* / *payload* / token | alamat ujung, muatan |
| cache / query | *cache* / *query*, kueri | tembolok |
| data center | Pusat Data, *data center* | — |

**Gaya rumah menang.** Bila pengguna memakai "*backup*" secara konsisten, ikuti dan catat di
Preferensi pengguna (SKILL.md). Lint hanya memberi INFO untuk istilah ini.

## 6. Ejaan dan notasi teknis (EYD V)

- **Waktu: `pukul 09.00 WIB`** dengan titik (EYD tanda titik #7). Titik dua hanya di kode, log, atau stempel waktu ISO.
- **Rentang**: tanda pisah tanpa spasi, `2019—2022`, `Senin—Jumat`, `pukul 08.00—17.00`; atau `s.d.` (bukan `s/d`).
- **Bilangan**:
  - ribuan bertitik untuk jumlah (`13.000`), tetapi tahun, nomor port, versi, dan ID tidak bertitik;
  - desimal koma: `99,9%`, `12,5 GB`;
  - persen rapat: `5%`;
  - satuan berspasi: `10 GB`, `2 detik`;
  - mata uang rapat: `Rp5.000.000,00`.
- Jangan mengawali kalimat dengan angka: "Sebanyak 2.500 transaksi ...".
- **Judul**: huruf awal kapital setiap kata kecuali kata tugas, dan tanpa titik di akhir.
  Contoh: "Prosedur Pemulihan atas Permintaan".
- **Singkatan**:
  - kepanjangan pada kemunculan pertama: "Sistem Pemerintahan Berbasis Elektronik (SPBE)";
  - akronim inisial ditulis kapital tanpa titik (API, DRC);
  - `dll.`, `dsb.`, `hlm.` diberi titik; `s.d.`, `a.n.`, `u.p.` bertitik per huruf.
- **Bentuk terikat** ditulis serangkai: antarmuka, nonfungsional, multipengguna, pascapemulihan.
  Sebelum kapital atau kata asing miring diberi tanda hubung: pra-UAT, pasca-*deployment*.
- **Imbuhan + kata asing**: mem-*backup* (dengan tanda hubung). Lebih baik pakai verba Indonesia (mencadangkan).
- Kata depan dipisah: di bawah, di mana, ke depan. Imbuhan di- dirangkai: diakses, diinput → dimasukkan.
- **Daftar**:
  - titik dua hanya setelah pernyataan lengkap;
  - butir yang melanjutkan kalimat diawali huruf kecil, dipisah titik koma, dengan "dan"/"atau" sebelum butir terakhir;
  - butir berupa kalimat lengkap diawali kapital dan diakhiri titik.
- Koma: setelah "Oleh karena itu,", sebelum "tetapi", "melainkan", "sedangkan".

## 7. Struktur paragraf dokumen korporat

- Kalimat pertama paragraf menyatakan pokoknya; kalimat berikutnya merinci.
- Bagian **Tujuan** satu atau dua kalimat: "Prosedur ini menetapkan ... agar ...".
- **Ruang lingkup** menyebut yang termasuk dan yang tidak termasuk.
- **Rujukan memakai nomor**: "sebagaimana diatur pada Bagian 6.1", "lihat Tabel 2".
  Jangan menulis "di atas", "tersebut di bawah", atau "sebelumnya".
- Satu sumber kebenaran untuk angka (jadwal, SLA, RTO/RPO). Bagian lain merujuk, tidak menyalin.
- Hindari sisa salin-tempel: nama produk, versi, dan nomor dokumen dicocokkan dengan sampul.
