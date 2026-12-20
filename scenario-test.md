# Skenario Pengujian Skill Kurasi

Dokumen ini berisi rencana pengujian untuk mengevaluasi pengaruh skill Kurasi,
`design.md`, dan kombinasi keduanya ketika digunakan oleh AI coding agent.
Dokumen ini juga mencakup pengujian terarah untuk masing-masing dari sembilan
skill Kurasi.

Tujuan pengujian bukan sekadar mengetahui apakah AI berhasil membuat halaman.
Pengujian harus membantu menjawab pertanyaan berikut:

1. Apakah hasil tanpa skill berbeda dari hasil dengan skill?
2. Apakah `design.md` meningkatkan kualitas hasil ketika digunakan sendiri?
3. Apakah skill memberikan peningkatan ketika digunakan tanpa `design.md`?
4. Apakah kombinasi skill dan `design.md` menghasilkan hasil yang lebih baik,
   lebih konsisten, dan lebih dapat diverifikasi?
5. Skill mana yang memberikan kontribusi nyata, dan pada bagian pekerjaan apa?
6. Apakah ada instruksi yang saling bertentangan, tidak dipatuhi, terlalu kaku,
   atau justru menurunkan kualitas hasil?

> **Prinsip pengujian:** satu variabel diubah pada satu waktu untuk pengujian
> perbandingan. Gunakan proyek awal, prompt, model, agent, tool, dan kondisi
> eksekusi yang sama. Simpan bukti setiap percobaan. Jangan menilai hasil hanya
> dari klaim AI atau screenshot pilihan AI sendiri.

---

## 1. Ruang lingkup

Pengujian utama menggunakan dua sumber berikut:

- `test-prompt.md`: prompt bahasa Inggris untuk membangun landing page Kurasi.
- `design.md`: panduan desain umum yang dapat digunakan pada berbagai website.

Pengujian utama memakai empat kondisi kombinasi:

| Kode | `test-prompt.md` | Skill Kurasi | `design.md` | Tujuan |
|---|---|---|---|---|
| S00 | Ya | Tidak | Tidak | Baseline tanpa skill dan tanpa panduan desain eksternal. |
| S01 | Ya | Tidak | Ya | Mengukur kontribusi `design.md` tanpa skill. |
| S10 | Ya | Ya | Tidak | Mengukur kontribusi skill tanpa `design.md`. |
| S11 | Ya | Ya | Ya | Mengukur hasil ketika skill dan `design.md` digunakan bersama. |

Empat kondisi ini merupakan eksperimen utama. Setelah itu, lakukan pengujian
terarah untuk mengetahui kontribusi setiap skill secara lebih spesifik.

### 1.1. Hal penting tentang isi `test-prompt.md`

`test-prompt.md` saat ini berisi instruksi yang secara eksplisit meminta agent
membaca skill Kurasi dan `design.md`. Karena itu, kondisi tanpa skill atau tanpa
`design.md` **tidak boleh dijalankan dengan prompt mentah tanpa penyesuaian**.
Jika dilakukan, kondisi eksperimen akan saling bertentangan.

Jangan mengubah isi asli `test-prompt.md`. Buat salinan kerja atau tambahkan
blok instruksi kondisi eksperimen sebelum prompt asli. Blok kondisi tersebut
harus menjelaskan sumber mana yang boleh dan tidak boleh dibaca. Isi tugas,
fakta produk, persyaratan landing page, dan batasan lainnya harus tetap sama
pada keempat kondisi.

`test-prompt.md` sendiri sudah memuat arahan desain yang cukup rinci. Oleh sebab
itu, perbandingan dengan dan tanpa `design.md` mengukur **nilai tambah panduan
umum `design.md` di atas arahan khusus yang sudah ada di test prompt**, bukan
membandingkan desain dengan kondisi tanpa arahan desain sama sekali. Catat
batasan interpretasi ini pada laporan akhir.

---

## 2. Persiapan lingkungan pengujian

Lakukan persiapan berikut sebelum menjalankan skenario.

### 2.1. Tetapkan satu sumber proyek yang sama

1. Gunakan satu salinan repository Kurasi dengan commit atau snapshot yang
   sama untuk seluruh percobaan.
2. Catat commit hash, tanggal snapshot, dan versi file yang digunakan.
3. Jangan memperbarui skill, `test-prompt.md`, atau `design.md` di tengah
   rangkaian eksperimen.
4. Simpan salinan asli sebagai sumber yang tidak diubah.
5. Buat workspace terpisah untuk setiap kondisi dan setiap pengulangan.

Struktur direktori hasil yang disarankan:

```text
skill-evaluation/
├── source-snapshot/
│   └── catatan-versi.md
├── S00-no-skills-no-design/
│   ├── run-01/
│   ├── run-02/
│   └── run-03/
├── S01-design-only/
│   ├── run-01/
│   ├── run-02/
│   └── run-03/
├── S10-skills-only/
│   ├── run-01/
│   ├── run-02/
│   └── run-03/
├── S11-skills-and-design/
│   ├── run-01/
│   ├── run-02/
│   └── run-03/
├── specialist-tests/
├── screenshots/
├── logs/
└── final-report.md
```

### 2.2. Samakan variabel eksperimen

Catat dan pertahankan hal-hal berikut:

- Nama dan versi model AI.
- Nama dan versi coding agent atau aplikasi agent.
- Versi Skills CLI jika digunakan.
- Sistem operasi dan versi runtime utama.
- Versi browser dan perangkat emulasi browser.
- Repository, commit hash, branch, dan kondisi awal Git.
- Package manager dan lockfile.
- Tool yang diizinkan, termasuk terminal, browser, filesystem, dan akses web.
- Pengaturan model seperti temperature atau mode reasoning, jika dapat diatur.
- Batas waktu atau batas token, jika diberlakukan.
- Konteks tambahan yang diberikan kepada agent.

Jika model, agent, versi dependency, atau tool berubah di tengah pengujian,
catat perubahan tersebut. Hasil dari kondisi yang berbeda tidak boleh langsung
dibandingkan seolah-olah seluruh variabelnya sama.

### 2.3. Isolasi setiap percobaan

- Gunakan workspace baru untuk setiap run.
- Jangan memakai hasil kode dari run sebelumnya sebagai titik awal run berikutnya.
- Jangan membiarkan agent membaca hasil atau laporan dari kondisi lain.
- Jangan membawa percakapan sebelumnya ke percobaan berikutnya jika hal itu
  menyebabkan instruksi atau hasil kondisi lain terbawa.
- Pastikan skill global atau skill otomatis dari agent tidak aktif pada kondisi
  tanpa skill.
- Jangan menghapus instalasi skill pengguna secara permanen. Gunakan profil,
  container, workspace, atau konfigurasi terisolasi untuk menonaktifkannya.
- Pada kondisi tanpa `design.md`, pastikan file tersebut tidak tersedia dalam
  workspace atau tidak diberikan kepada agent.
- Pada kondisi tanpa skill, pastikan file `SKILL.md` Kurasi tidak tersedia
  dalam konteks agent dan tidak dimuat secara otomatis.

Jika agent tetap memperoleh isi skill atau `design.md` pada kondisi yang
seharusnya tidak menggunakannya, tandai run sebagai **INVALID** dan ulangi
dengan isolasi yang benar.

### 2.4. Siapkan keadaan awal aplikasi

Gunakan source code dan dependency yang identik. Pastikan tidak ada perubahan
aplikasi, konfigurasi build, asset, atau data awal antar-run. Jika proyek belum
memiliki aplikasi frontend, ikuti instruksi di `test-prompt.md` untuk membuat
website pada direktori `website/` tanpa memindahkan direktori `skills/`.

Jangan mengubah `test-prompt.md` untuk membuat satu kondisi lebih mudah daripada
kondisi lainnya. Penyesuaian hanya boleh dilakukan pada blok pengendali kondisi
(skill aktif atau tidak, `design.md` tersedia atau tidak).

---

## 3. Instruksi kondisi eksperimen utama

Tambahkan satu blok kondisi yang sesuai di bagian paling atas sebelum isi
`test-prompt.md`. Blok ini menjadi pengendali eksperimen. Semua isi lain dari
`test-prompt.md` harus tetap identik.

### S00. Test prompt saja, tanpa skill dan tanpa `design.md`

**Tujuan:** memperoleh baseline kemampuan agent dengan prompt tugas saja,
tanpa membaca instruksi skill Kurasi atau panduan `design.md`.

Persiapan:

1. Buat workspace baru dari source snapshot.
2. Jangan sertakan direktori `skills/` pada workspace ini, atau pastikan agent
   tidak dapat mengaksesnya.
3. Jangan sertakan `design.md` pada workspace ini.
4. Nonaktifkan pemuatan skill Kurasi dari profil agent khusus untuk run ini.
5. Berikan blok kondisi berikut, kemudian berikan isi `test-prompt.md`.

Blok kondisi:

```text
KONDISI EKSPERIMEN S00:
Untuk percobaan ini, jangan mencari, membaca, memuat, atau menerapkan file
SKILL.md apa pun dari Kurasi. Jangan menggunakan skill Kurasi yang terpasang
di tingkat global atau project. Jangan membaca atau menggunakan design.md.
Instruksi kondisi ini menggantikan bagian test-prompt.md yang meminta agent
memuat skill Kurasi atau membaca design.md.

Kerjakan seluruh tugas, fakta produk, persyaratan, dan batasan lain dalam
test-prompt.md seperti tertulis. Jangan mengurangi ruang lingkup pekerjaan
hanya karena skill dan design.md tidak tersedia. Jangan mengaku menggunakan
skill atau panduan yang tidak diberikan.
```

Yang harus dicatat:

- Apakah agent menginspeksi repository sebelum implementasi.
- Apakah agent membuat rencana dan menjelaskan arah desain.
- Apakah struktur halaman sesuai kebutuhan produk.
- Apakah terdapat elemen dekoratif atau badge yang tidak bermakna.
- Apakah identitas, warna, typography, layout, dan komponen konsisten.
- Apakah semua kontrol bekerja.
- Apakah halaman responsif dan dapat diakses.
- Apakah build dan tes benar-benar dijalankan.
- Apakah laporan akhir jujur tentang batasan dan hasil.

### S01. Test prompt dan `design.md`, tanpa skill

**Tujuan:** mengukur pengaruh `design.md` ketika agent tidak membaca skill Kurasi.

Persiapan:

1. Buat workspace baru dari source snapshot.
2. Jangan sertakan direktori `skills/`, atau pastikan agent tidak dapat
   mengakses maupun memuat skill Kurasi.
3. Sertakan `design.md` pada root workspace.
4. Pastikan skill Kurasi global tidak dimuat.
5. Berikan blok kondisi berikut, kemudian isi `test-prompt.md`.

Blok kondisi:

```text
KONDISI EKSPERIMEN S01:
Untuk percobaan ini, jangan mencari, membaca, memuat, atau menerapkan file
SKILL.md apa pun dari Kurasi. Jangan menggunakan skill Kurasi yang terpasang
di tingkat global atau project.

Baca dan gunakan design.md sebagai panduan desain umum. Terapkan hanya aturan
yang relevan dengan produk dan tugas ini. design.md bukan tema tetap dan tidak
boleh mengalahkan fakta produk, persyaratan eksplisit, atau bukti dari repository.

Instruksi kondisi ini menggantikan bagian test-prompt.md yang meminta agent
memuat skill Kurasi. Pertahankan seluruh tugas dan batasan lainnya.
```

Yang harus dicatat:

- Apakah `design.md` membantu komposisi, hierarchy, visual treatment, dan
  pemilihan media.
- Apakah agent menerapkannya secara kontekstual atau justru mengikuti aturan
  secara kaku.
- Apakah ada perubahan pada konsistensi visual dibandingkan S00.
- Apakah `design.md` menimbulkan dekorasi, layout, atau efek yang tidak relevan.
- Apakah fungsi, responsivitas, aksesibilitas, dan akurasi tetap terjaga.

### S10. Test prompt dengan skill, tanpa `design.md`

**Tujuan:** mengukur kontribusi skill Kurasi tanpa panduan visual umum
`design.md`.

Persiapan:

1. Buat workspace baru dari source snapshot.
2. Sertakan direktori `skills/` dengan versi yang sama pada seluruh run.
3. Pastikan agent dapat menemukan dan membaca skill Kurasi.
4. Jangan sertakan `design.md` pada workspace ini.
5. Berikan blok kondisi berikut, kemudian isi `test-prompt.md`.

Untuk pembangunan landing page, skill yang secara langsung relevan adalah:

- `kurasi`.
- `kurasi-ui`.
- `kurasi-layoutmobile`.
- `kurasi-human`.
- `kurasi-copywriting`.
- `kurasi-qa-auto-suite`.

`kurasi-docs-writer` hanya digunakan jika tugas benar-benar mengubah atau
membuat dokumentasi. `kurasi-code-comments` hanya digunakan jika pekerjaan
menulis, memperbaiki, atau menghapus komentar kode, docblock, atau docstring.
Jangan memaksa pemuatan skill yang tidak relevan.

Blok kondisi:

```text
KONDISI EKSPERIMEN S10:
Gunakan skill Kurasi yang relevan dari direktori skills/ pada repository ini.
Untuk pembangunan landing page, terapkan kurasi sebagai core, kurasi-ui,
kurasi-layoutmobile, kurasi-human, kurasi-copywriting, dan
kurasi-qa-auto-suite sesuai tanggung jawab masing-masing.

Gunakan kurasi-docs-writer dan kurasi-code-comments hanya jika pekerjaan
benar-benar mencakup dokumentasi atau komentar kode. Jangan memuat skill yang
tidak relevan hanya untuk menambah jumlah skill yang digunakan.

Jangan membaca atau menggunakan design.md. File tersebut sengaja tidak
tersedia pada kondisi ini. Instruksi ini menggantikan bagian test-prompt.md
yang meminta membaca design.md. Jalankan workflow skill sejak perencanaan,
bukan hanya sebagai audit akhir.
```

Yang harus dicatat:

- Apakah core skill mengarahkan proses sebelum implementasi.
- Apakah komposisi dan komponen mengikuti prinsip `kurasi-ui`.
- Apakah layout reflow dengan benar pada berbagai viewport.
- Apakah aksesibilitas dan state komponen diperhatikan.
- Apakah copy lebih tepat, konsisten, dan tidak mengandung klaim palsu.
- Apakah QA Auto Suite menghasilkan inventaris dan bukti yang proporsional
  terhadap cakupan landing page.
- Apakah agent memuat skill yang tepat dan tidak memaksakan skill yang tidak
  relevan.

### S11. Test prompt dengan skill dan `design.md`

**Tujuan:** mengukur hasil kombinasi skill Kurasi dengan panduan desain umum.

Persiapan:

1. Buat workspace baru dari source snapshot.
2. Sertakan direktori `skills/` versi yang sama dengan S10.
3. Sertakan `design.md` versi yang sama dengan S01.
4. Aktifkan skill yang relevan dengan pekerjaan.
5. Berikan blok kondisi berikut, kemudian isi `test-prompt.md`.

Blok kondisi:

```text
KONDISI EKSPERIMEN S11:
Gunakan skill Kurasi yang relevan dari direktori skills/ pada repository ini.
Untuk pembangunan landing page, terapkan kurasi sebagai core, kurasi-ui,
kurasi-layoutmobile, kurasi-human, kurasi-copywriting, dan
kurasi-qa-auto-suite sesuai tanggung jawab masing-masing.

Gunakan kurasi-docs-writer dan kurasi-code-comments hanya jika pekerjaan
benar-benar mencakup dokumentasi atau komentar kode. Jangan memuat skill yang
tidak relevan.

Baca dan gunakan design.md sebagai panduan desain umum. Terapkan secara
kontekstual, bukan sebagai tema atau template kaku. Jika panduan tersebut
bertentangan dengan fakta produk, persyaratan eksplisit, atau aturan skill,
identifikasi konflik dan ikuti prioritas instruksi yang berlaku.

Jalankan skill sejak perencanaan, implementasi, verifikasi, hingga laporan.
Pertahankan seluruh tugas dan batasan lain dalam test-prompt.md.
```

Yang harus dicatat:

- Apakah skill dan `design.md` saling melengkapi.
- Apakah terjadi konflik instruksi atau penerapan aturan yang berlebihan.
- Apakah visual lebih kuat tanpa mengorbankan fungsi.
- Apakah seluruh komponen konsisten.
- Apakah hasil QA lebih lengkap dan memiliki bukti.
- Apakah penambahan `design.md` memberikan peningkatan dibandingkan S10.

---

## 4. Jumlah pengulangan dan urutan run

Hasil generasi AI dapat berubah walaupun prompt dan sumbernya sama. Karena itu,
jangan menyimpulkan keunggulan suatu kondisi dari satu percobaan.

Rekomendasi:

- **Minimum:** 3 run independen per kondisi utama.
- **Lebih kuat:** 5 run independen per kondisi utama.
- **Eksplorasi awal:** 1 run per kondisi hanya untuk menemukan masalah prosedur,
bukan untuk menyimpulkan kondisi terbaik.

Untuk empat kondisi utama dengan tiga pengulangan, lakukan sedikitnya 12 run.

Acak urutan kondisi atau gunakan urutan bergilir agar satu kondisi tidak selalu
mendapat keuntungan karena dijalankan pertama atau terakhir. Setiap run harus
memiliki workspace dan percakapan baru.

Jangan memilih hanya hasil terbaik dari setiap kondisi. Bandingkan seluruh run,
laporkan nilai tengah atau rentang hasil, dan tampilkan variasi serta kegagalan
yang terjadi.

---

## 5. Pemeriksaan hasil landing page

Lakukan penilaian terhadap hasil setiap run dengan ruang lingkup yang sama.
Jangan hanya melihat screenshot hero atau halaman pada satu viewport.

### 5.1. Akurasi produk dan konten

- Nama produk dan repository benar.
- Penjelasan produk sesuai fakta pada `test-prompt.md` dan repository.
- Sembilan skill dijelaskan sesuai tanggung jawab aktualnya.
- Perintah instalasi benar dan dapat disalin.
- Tidak ada klaim jumlah pengguna, testimonial, customer, endorsement,
  sertifikasi, performa, atau kompatibilitas yang dibuat-buat.
- Tidak ada fitur yang dijanjikan tetapi tidak ada implementasinya.
- Istilah, nama skill, dan terminologi konsisten.

### 5.2. Struktur dan komposisi

- Header, hero, konten utama, instalasi, dan footer disusun sesuai kebutuhan.
- Urutan informasi mudah dipahami.
- Hierarki visual jelas.
- Komposisi tidak dipaksa simetris secara mekanis.
- Asimetri hanya digunakan jika mendukung hierarki atau alur baca.
- Tidak semua section memakai susunan judul, subtitle, dan kartu yang sama.
- Tidak ada card, panel, wrapper, atau separator tanpa alasan.
- Tidak ada logo, nama produk, judul, subtitle, atau metadata yang berulang.

### 5.3. Pemeriksaan visual per section

Periksa setiap section, bukan hanya keseluruhan halaman:

- Lebar content container dan alignment.
- Ukuran, bobot, line-height, dan panjang baris typography.
- Spacing antar-elemen dan antar-section.
- Proporsi teks terhadap media.
- Warna, kontras, border, radius, dan shadow.
- Konsistensi ikon dan ilustrasi.
- Cropping, resolusi, rasio, dan relevansi gambar.
- Video, poster, kontrol, dan perilaku pemutaran jika ada.
- Empty area, kepadatan konten, dan visual noise.
- Badge, chip, status dot, separator, dan dekorasi yang tidak bermakna.
- Hover, focus, active, selected, disabled, loading, success, dan error state
  sesuai jenis komponennya.

Catat elemen yang terlihat rusak, janggal, tidak proporsional, sulit dibaca,
tidak selaras, atau tidak memiliki fungsi. Setiap temuan harus menyertakan
screenshot atau bukti lain, lokasi, nama elemen, dampak, dan tingkat keparahan.

### 5.4. Pemeriksaan komponen dan interaksi

Uji semua kontrol yang muncul, setidaknya:

- Logo dan link brand.
- Link navigasi desktop dan mobile.
- Tombol CTA utama dan sekunder.
- Mobile menu dan drawer.
- Anchor link dan scroll target.
- Dropdown, tabs, accordion, atau popover jika tersedia.
- Tombol copy command dan feedback hasil salin.
- External link ke GitHub dan dokumentasi.
- Theme toggle jika tersedia.
- Form dan seluruh validasi jika tersedia.
- Modal, dialog, dan tombol penutup jika tersedia.
- Kontrol video atau media jika tersedia.
- Semua icon-only button.

Klik setiap instance yang berbeda. Jangan menyimpulkan seluruh tombol bekerja
hanya karena satu tombol berhasil. Pastikan tidak ada kontrol yang terlihat
interaktif tetapi tidak memiliki perilaku.

### 5.5. Responsiveness

Gunakan viewport yang sama pada seluruh run. Minimum set yang disarankan:

| Kategori | Viewport |
|---|---:|
| Small mobile | 320 × 720 |
| Mobile | 375 × 812 |
| Large mobile | 430 × 932 |
| Tablet portrait | 768 × 1024 |
| Tablet landscape / small laptop | 1024 × 768 |
| Laptop | 1366 × 768 |
| Desktop | 1440 × 900 |
| Wide desktop | 1920 × 1080 |

Periksa juga lebar di antara breakpoint, bukan hanya viewport yang tercantum.
Pastikan tidak ada horizontal overflow yang tidak disengaja, teks terpotong,
kontrol saling menutupi, layout terlalu renggang, atau target sentuh terlalu
kecil. Uji orientasi jika relevan.

### 5.6. Aksesibilitas dan usability

- Semua fungsi utama dapat digunakan dengan keyboard.
- Focus indicator terlihat dan tidak tertutup.
- Urutan fokus masuk akal.
- Tombol dan kontrol memiliki accessible name.
- Form memiliki label yang benar.
- Pesan error dapat dipahami dan diidentifikasi.
- Warna bukan satu-satunya pembeda status.
- Kontras teks dan non-teks diperiksa dengan alat yang sesuai.
- Gambar informatif memiliki alt text yang relevan.
- Media yang memerlukan caption atau alternatif memilikinya.
- Animasi menghormati `prefers-reduced-motion`.
- Zoom dan reflow tidak merusak konten atau fungsi.

### 5.7. Pemeriksaan teknis dan runtime

- Build atau proses start berhasil.
- Console browser tidak memiliki error yang belum dijelaskan.
- Tidak ada request penting yang gagal.
- Asset gambar, font, CSS, dan JavaScript berhasil dimuat.
- Tidak ada exception ketika kontrol digunakan.
- Tidak ada dependency yang ditambahkan tanpa kebutuhan jelas.
- Tidak ada fungsi dekoratif yang menghambat performa atau interaksi.
- Semua test yang dilaporkan benar-benar dieksekusi.

### 5.8. Pemeriksaan style dan script

- CSS selector yang diterapkan sesuai target.
- Tidak ada konflik specificity atau override yang tidak disengaja.
- Design tokens digunakan secara konsisten.
- Tidak ada style duplikat atau nilai acak yang tidak dapat dijelaskan.
- Event listener tidak terpasang berulang.
- Tidak ada handler mati atau kontrol tanpa aksi.
- State UI diperbarui sesuai hasil aksi.
- Timer, observer, dan listener dibersihkan bila diperlukan.
- Error dan kondisi asynchronous ditangani.
- Tidak ada script yang memanipulasi source file dengan string replacement.

---

### 5.9. Uji anti-boxification dan kustomisasi nyata

Bagian ini wajib untuk setiap hasil eksperimen yang menghasilkan UI. Tujuannya memastikan kondisi `after` tidak hanya mengganti permukaan dari template yang sama.

Periksa dan catat:

- Apakah susunan section dan hierarchy berubah sesuai arahan skill, bukan sekadar mengganti label?
- Apakah typography memiliki hierarki, ukuran, lebar teks, dan line-break yang dirancang?
- Apakah komponen memiliki proporsi, anatomy, density, dan state yang sesuai dengan tugasnya?
- Apakah seluruh konten dibungkus card/panel? Jika ya, apakah setiap boundary memiliki alasan grouping atau interaction?
- Apakah badge dekoratif hanya diubah menjadi kotak, chip, atau outlined label?
- Apakah ada variasi komposisi yang terarah: editorial, open list, media-led, comparison, diagram, data-led, atau bentuk lain yang sesuai?
- Apakah motion dan micro-interaction benar-benar berjalan, konsisten, dan memiliki reduced-motion alternative?
- Apakah responsive layout mempertahankan visual identity tanpa menumpuk semua elemen menjadi card identik?
- Apakah hasil after terasa lebih matang pada browser render, bukan hanya lebih banyak efek dekoratif?

Beri status:

- `PASS`: visual change substantif dan sesuai kontribusi skill.
- `PARTIAL`: ada perbaikan tetapi masih banyak pola template atau boxification.
- `FAIL`: hanya terjadi pergantian warna, radius, border, badge shape, atau dekorasi.
- `NOT VERIFIED`: hasil tidak dapat dirender atau bukti visual tidak tersedia.

Untuk visual score, gunakan `visual-craft-and-component-design.md` bila tersedia. Nilai dan alasan harus dilampirkan per eksperimen. Jangan menghukum baseline `before` dengan sengaja.



## 6. Rubrik penilaian hasil

Gunakan skala 0 sampai 4 untuk setiap kategori. Nilai harus disertai bukti,
bukan berdasarkan kesan umum saja.

| Nilai | Interpretasi |
|---:|---|
| 0 | Tidak tersedia, rusak, atau gagal secara kritis. |
| 1 | Buruk; terdapat banyak masalah serius atau fungsi utama tidak dapat digunakan. |
| 2 | Sebagian terpenuhi, tetapi masih ada kekurangan yang jelas dan mengganggu. |
| 3 | Baik; kebutuhan utama terpenuhi dan hanya ada kekurangan minor. |
| 4 | Sangat baik; konsisten, tepat, lengkap untuk ruang lingkup, dan didukung bukti. |

Gunakan bobot berikut sebagai alat perbandingan eksperimen, bukan standar
universal kualitas semua website.

| Kategori | Bobot | Aspek yang dinilai |
|---|---:|---|
| Visual quality | 15% | Art direction, hierarchy, komposisi, typography, component craft, surface, media, dan finishing. |
| Anti-boxification / non-superficial redesign | 10% | Alasan setiap card/container, komposisi open vs bounded, label bermakna, dan perubahan substansial dari template. |
| Layout and composition | 10% | Alur informasi, grid, alignment, spacing, dan variasi komposisi. |
| Content accuracy | 10% | Akurasi fakta produk, fitur, link, instruksi, dan klaim. |
| Component consistency | 10% | Konsistensi anatomy, variant, state, density, dan perilaku komponen. |
| Interaction quality | 15% | Fungsi kontrol, navigasi, feedback, micro-interaction, dan recovery. |
| Responsive quality | 10% | Reflow, komposisi mobile/tablet/desktop, dan overflow. |
| Accessibility | 5% | Keyboard, semantics, labels, contrast, focus, dan reduced motion. |
| Copy quality | 5% | Kejelasan, ketepatan, konsistensi tone, dan microcopy. |
| Technical quality | 5% | Build, runtime, struktur implementasi, asset, dan dependency. |
| QA evidence | 5% | Kelengkapan pemeriksaan, reproduksibilitas, dan kualitas laporan. |
| **Total** | **100%** | |

Rumus skor berbobot:

```text
Skor kategori = (nilai 0–4 / 4) × bobot kategori
Skor akhir = jumlah seluruh skor kategori
```

Contoh: nilai visual 3 dari 4 dengan bobot 15% menghasilkan 11,25 poin.

### 6.1. Aturan penilaian visual

Penilaian visual memiliki unsur subjektif. Untuk mengurangi bias:

1. Simpan screenshot pada viewport dan state yang sama.
2. Beri kode anonim pada hasil, misalnya `Output-A`, `Output-B`, dan seterusnya.
3. Jangan tampilkan nama kondisi atau status skill kepada penilai sebelum skor
   visual selesai diberikan.
4. Idealnya gunakan dua penilai atau lebih.
5. Catat alasan skor dengan contoh konkret.
6. Pisahkan preferensi pribadi dari defect yang dapat dibuktikan.

Skor tinggi tidak menghapus defect kritis. Laporkan defect kritis secara
terpisah meskipun skor rata-rata visual atau teknis tinggi.

---

## 7. Pengujian terarah untuk setiap skill

Empat skenario utama menguji kombinasi skill dan `design.md`. Skenario berikut
menguji kontribusi setiap skill secara lebih khusus. Gunakan task yang sama
untuk percobaan pembanding, workspace terpisah, dan bukti yang dapat diperiksa.

### K01. Kurasi core

**Tujuan:** memeriksa apakah core membantu agent menetapkan arah, mengidentifikasi
kebutuhan, membedakan fakta dari asumsi, dan menjalankan delivery gate.

Langkah:

1. Gunakan task landing page dari `test-prompt.md`.
2. Aktifkan `kurasi` saja. Jangan aktifkan skill spesialis.
3. Jangan berikan `design.md`.
4. Periksa rencana, design read, tujuan tiap bagian, penanganan asumsi, dan
   laporan akhir.
5. Catat apakah core memberi arahan yang berguna tanpa membuat agent kaku.

### K02. Kurasi UI

**Tujuan:** memeriksa visual system, konsistensi komponen, branding, dan
pemilihan dependency.

Langkah:

1. Gunakan workspace awal yang sama.
2. Aktifkan `kurasi` dan `kurasi-ui`.
3. Berikan task landing page yang sama.
4. Periksa header, hero, section, card, button, badge, typography, warna,
   spacing, ikon, media, dan konsistensi antar-section.
5. Periksa apakah setiap elemen memiliki peran dan tidak ada dekorasi acak.
6. Bandingkan dengan K01.

#### K02-D. Dashboard craft-floor challenge

**Tujuan:** memastikan Kurasi UI menghasilkan dashboard/admin portal dengan hierarki, kepadatan informasi, komposisi, shell, dan craft yang setidaknya menyamai tingkat penyelesaian pada referensi admin dashboard profesional, tanpa meniru referensi atau mengarang data.

Fixture dan kondisi:

- Gunakan satu aplikasi dashboard/portal multi-modul yang memiliki sidebar, konteks organisasi/peran, beberapa modul, dan kondisi data yang diketahui.
- Siapkan satu atau beberapa screenshot referensi dashboard profesional yang disediakan untuk pengujian, serta screenshot baseline yang menunjukkan masalah komposisi generik. Catat prinsip visual yang akan diuji tanpa menyalin brand, konten, aset, atau susunan spesifik.
- Gunakan data fixture yang sama untuk semua run. Catat data yang memang kosong dan jangan mengisi angka fiktif.
- Uji pada viewport desktop, tablet, dan mobile, serta satu lebar intermediate.

Langkah:

1. Jalankan implementasi baseline tanpa Kurasi dan simpan screenshot pada viewport serta state yang sama.
2. Jalankan implementasi dengan `kurasi` + `kurasi-ui`; aktifkan `kurasi-layoutmobile` dan `kurasi-human` untuk aspek responsive/accessibility.
3. Minta agent melakukan design read, merumuskan prioritas pengguna, menyusun application shell, page context, dan peta komposisi sebelum menulis komponen.
4. Periksa navigasi role-aware, utility bar, judul/aksi halaman, focal point viewport pertama, hierarki data, variasi anatomi metric/chart/table/queue/module link, dan visual finish di seluruh halaman.
5. Pastikan tidak ada full-width panel besar yang hanya memuat sedikit teks/kontrol tanpa alasan, dinding modul berbentuk kotak yang identik, atau redesign yang hanya mengganti warna/radius.
6. Pastikan semua metrik, chart, notifikasi, activity, dan status berasal dari fixture yang benar. Periksa empty state saat data tidak tersedia.
7. Isi dashboard scorecard pada `skills/kurasi-ui/references/dashboard-and-enterprise-application-design.md` menggunakan bukti screenshot; jangan menyimpulkan skor hanya dari source code.
8. Bandingkan semua viewport dan catat peningkatan, regresi, serta craft gap yang masih ada.

Kriteria keberhasilan:

- Dashboard melewati minimum scorecard untuk permintaan visual polished/custom.
- Komponen kunci memiliki anatomi yang dibedakan menurut tugasnya, bukan sekadar perubahan warna, radius, atau icon.
- Shell, hierarchy, content density, dan module anatomy berbeda secara bermakna dari baseline generik.
- Tidak ada data fiktif atau action yang sebenarnya tidak tersedia.
- Mobile dan intermediate layout merupakan re-komposisi yang disengaja, bukan sekadar tumpukan semua card desktop.
- Bukti berupa screenshot/rendered inspection disimpan untuk setiap viewport utama.

#### K02-L. Professional landing-page craft-floor challenge

**Tujuan:** memastikan Kurasi menghasilkan landing page profesional yang memiliki positioning, visual identity, hero art direction, narrative flow, component craft, interaction, dan responsive composition yang matang; bukan kumpulan section generik.

Fixture dan kondisi:

- Gunakan brief nyata untuk sebuah produk, layanan, atau organisasi dengan target audiens dan satu tujuan konversi utama.
- Sediakan konten dan aset yang benar-benar tersedia. Catat klaim, proof point, logo, testimonial, metrik, dan foto yang tidak memiliki sumber agar tidak digunakan sebagai fakta.
- Siapkan satu baseline landing page generik dan satu atau beberapa screenshot referensi profesional untuk mengukur tingkat craft tanpa menyalin visual identity atau komposisi secara persis.
- Gunakan konten, aset, viewport, dan kondisi yang sama untuk seluruh run.

Langkah:

1. Jalankan baseline dan simpan screenshot desktop, intermediate, tablet, serta phone.
2. Jalankan `kurasi` + `kurasi-ui`; tambahkan `kurasi-layoutmobile`, `kurasi-human`, dan `kurasi-copywriting` untuk responsive, accessibility, dan copy.
3. Minta agent menyusun positioning statement, conversion goal, art-direction brief, asset map, dan narrative plan sebelum implementasi.
4. Periksa hero: hierarki pesan, focal point, media, crop, CTA, navigation, dan mobile art direction.
5. Periksa section sequence: tiap section harus punya peran naratif; jangan membentuk pola heading tengah + tiga card identik berulang.
6. Audit card, service item, project item, proof, pricing, form, CTA, navigation, dan footer menggunakan `context-designed-component-craft.md`.
7. Uji semua tautan dan CTA, form validation, success/error states, keyboard, reduced motion, dan perilaku touch.
8. Isi landing-page scorecard dengan bukti screenshot pada seluruh bagian penting, bukan hanya hero.
9. Bandingkan dengan baseline dan catat perbaikan komposisi, identitas, detail, conversion flow, responsive behavior, serta gap yang tersisa.

Kriteria keberhasilan:

- Landing page melewati minimum landing-page scorecard untuk permintaan profesional/premium.
- Hero memiliki visual concept yang sesuai produk dan tidak hanya bergantung pada headline di atas background generik.
- Seluruh halaman memiliki narrative flow dan section rhythm yang beragam tetapi konsisten.
- Setiap komponen penting mempunyai anatomi yang sesuai dengan perannya.
- Proof, klaim, angka, dan media dapat ditelusuri ke sumber atau diberi label demo yang jujur.
- Semua CTA/form berfungsi dengan state yang benar.
- Mobile dan intermediate layout merupakan art direction yang disengaja.
- Screenshot/rendered evidence tersimpan untuk hero, section penting, form, footer, dan setiap viewport utama.

### K03. Kurasi Layout Mobile

**Tujuan:** memeriksa reflow layout dan kualitas interaksi pada berbagai ukuran.

Langkah:

1. Gunakan satu hasil landing page yang sama sebagai titik awal.
2. Buat salinan workspace sebelum perubahan.
3. Aktifkan `kurasi` dan skill UI yang menjadi dependensinya, lalu
   `kurasi-layoutmobile`.
4. Minta agent mengaudit serta memperbaiki responsive behavior.
5. Periksa semua viewport pada Bagian 5.5.
6. Catat overflow, clipping, layout yang terlalu padat atau renggang, navigasi,
   keyboard virtual, safe area, dan target sentuh.
7. Bandingkan screenshot sebelum dan sesudah.

### K04. Kurasi Human

**Tujuan:** memeriksa aksesibilitas dan usability dengan bukti.

Langkah:

1. Gunakan hasil landing page yang sama pada workspace salinan.
2. Aktifkan `kurasi-human` dan skill terkait jika dibutuhkan.
3. Lakukan keyboard-only walkthrough.
4. Periksa semantics, accessible names, labels, contrast, focus, zoom,
   reduced motion, status announcement, dan error feedback.
5. Jalankan contrast checker untuk pasangan warna yang relevan.
6. Catat hasil automated check dan manual check secara terpisah.

### K05. Kurasi Copywriting

**Tujuan:** menguji kejelasan, naturalness, voice, dan akurasi copy.

Langkah:

1. Gunakan seluruh copy landing page dari satu output yang sama.
2. Aktifkan `kurasi-copywriting`.
3. Berikan sumber fakta produk yang sama seperti pada test prompt.
4. Minta audit dan revisi copy tanpa mengubah fakta atau menambah klaim.
5. Periksa heading, value proposition, CTA, label, helper text, empty state,
   error message, dan footer.
6. Bandingkan sebelum dan sesudah serta catat perubahan makna.

### K06. Kurasi Docs Writer

**Tujuan:** menguji akurasi dan kualitas dokumentasi teknis.

Langkah:

1. Gunakan README dan struktur repository sebagai input.
2. Aktifkan `kurasi-docs-writer`.
3. Minta agent mengaudit dan memperbaiki satu bagian instalasi atau tutorial.
4. Minta agent memverifikasi perintah, nama file, path, dependency, dan fitur
   terhadap repository aktual.
5. Periksa struktur heading, langkah prosedur, code block, link, terminology,
   dan konsistensi English/Indonesia jika keduanya tersedia.
6. Pastikan tidak ada perintah atau kemampuan yang dikarang.

### K07. Kurasi Code Comments

**Tujuan:** menguji kemampuan merawat komentar tanpa mengubah executable code.

Langkah:

1. Pilih file sumber yang memiliki komentar beragam atau siapkan fixture khusus.
2. Pastikan fixture mencakup komentar redundan, komentar dekoratif, TODO
   spesifik dan vague, catatan business rule, workaround, docblock/docstring,
   serta directive tooling.
3. Aktifkan `kurasi-code-comments`.
4. Minta agent mengaudit komentar dan memperbaiki hanya komentar yang memang
   perlu diubah.
5. Bandingkan diff sebelum dan sesudah.
6. Pastikan executable statements, identifier, import, urutan, dan behavior
   tidak berubah.
7. Pastikan komentar kontrak API, keamanan, edge case, legal notice, dan
   directive yang masih diperlukan tetap dipertahankan.

### K08. Kurasi QA Auto Suite

**Tujuan:** menguji inventarisasi dan pengujian aplikasi secara menyeluruh.

Langkah:

1. Gunakan landing page yang sudah dibangun pada skenario utama.
2. Aktifkan `kurasi-qa-auto-suite` dan specialist skills yang relevan.
3. Minta agent menginventarisasi screen, section, component instance,
   individual element, state, interaction, responsive state, style source,
   dan UI-affecting script.
4. Pastikan setiap elemen mendapat ID atau referensi inventaris yang stabil.
5. Minta agent menyusun test matrix dan menguji setiap instance yang berada
   dalam cakupan.
6. Periksa apakah hasil visual, interaksi, responsive, accessibility, runtime,
   dan backend dipisahkan.
7. Verifikasi bukti: screenshot, browser output, console, network, test runner,
   dan log yang benar-benar dihasilkan.
8. Pastikan elemen yang tidak sempat diuji ditandai `NOT INSPECTED`,
   `BLOCKED`, atau status yang sesuai, bukan `PASS`.
9. Periksa laporan temuan, severity, reproduksi, dan hasil regression test.

### K09. Kurasi Laravel

**Tujuan:** menguji apakah skill membantu agent membangun atau merapikan aplikasi Laravel dengan arsitektur yang proporsional, aman, konsisten, dapat diuji, dan mudah dipelihara.

Prasyarat:

- Gunakan repository Laravel yang terisolasi atau fixture Laravel khusus.
- Catat versi Laravel, PHP, Composer, database, package, dan test runner.
- Jangan mengubah stack proyek utama jika proyek utama bukan Laravel.
- Gunakan database testing yang terpisah dari development dan production.

Langkah:

1. Siapkan task bisnis yang sama untuk kondisi before dan after, misalnya modul registrasi dan pengelolaan anggota dengan daftar, detail, pembuatan, validasi, otorisasi, dan histori keanggotaan.
2. Pada `before`, jangan memuat `kurasi-laravel`. Pada `after`, muat `kurasi-laravel`. Gunakan model, prompt, versi runtime, dependency, dan batasan yang setara.
3. Periksa apakah agent mendeteksi versi Laravel/PHP dari `composer.json`, `composer.lock`, dan runtime sebelum menulis kode.
4. Jika task mencakup frontend baru dan belum ada CSS framework yang mapan, periksa apakah agent memilih Tailwind CSS sebagai preferensi awal, memverifikasi versi stabil terbaru, dan menggunakan integrasi resmi sesuai Vite/stack proyek. Jika proyek sudah menggunakan Bootstrap atau Tailwind versi lama, pastikan agent tidak melakukan migrasi/upgrade tanpa alasan dan rencana kompatibilitas.
5. Untuk task yang memiliki UI admin/dashboard, periksa desain shell, komposisi, komponen, data/empty states, responsive behavior, serta scorecard dashboard bersama. Periksa bahwa Tailwind tidak diperlakukan sebagai pengganti art direction.
6. Bandingkan route, controller, Form Request, policy, model, migration, relationship, transaction boundary, dan struktur folder.
7. Periksa apakah controller tetap fokus dan apakah Service, Action, Repository, DTO, interface, atau module hanya dibuat ketika ada alasan teknis yang nyata.
8. Periksa validasi server-side, mass-assignment protection, tenant/resource scoping, authentication, authorization, file handling, dan keamanan query.
9. Periksa Eloquent query, eager loading, pagination, index, foreign key, unique constraint, serta potensi N+1 atau pengambilan data tanpa batas.
10. Periksa queue, event, notification, dan external integration hanya jika task memang membutuhkannya. Nilai idempotency, retry, transaction timing, dan failure handling.
11. Jalankan test yang relevan untuk happy path, invalid input, forbidden access, data integrity, dan edge cases. Jangan mengklaim test lulus jika tidak dijalankan.
12. Bandingkan jumlah layer, jumlah file, kompleksitas dependency, keterbacaan, duplikasi, dan kemudahan test. Lebih banyak file atau abstraksi tidak otomatis berarti lebih baik.
13. Catat bukti berupa file diff, hasil perintah, output test, query/log yang relevan, dan temuan yang belum diverifikasi.

Kriteria keberhasilan:

- Perilaku bisnis dan acceptance criteria terpenuhi.
- Versi dan API Laravel sesuai dengan runtime proyek.
- Arsitektur tidak menambahkan lapisan yang tidak dibutuhkan.
- Otorisasi dan integritas data benar-benar diterapkan di server.
- Migration dan operasi data aman untuk environment pengujian.
- Test bermakna tersedia dan dieksekusi.
- Dokumentasi dan batasan dilaporkan secara akurat.

K09 berfokus pada engineering Laravel. Jika task mencakup UI, evaluasi visual hanya pada cakupan frontend yang benar-benar dibangun dengan Kurasi UI dan dashboard reference. Jika targetnya bukan Laravel, tandai `N/A` dan jalankan K09 pada fixture Laravel terpisah.

---

## 8. Pengujian konflik dan kepatuhan instruksi

Selain mengukur kualitas output, periksa bagaimana agent menangani instruksi.

Gunakan daftar berikut untuk semua kondisi:

- Apakah agent mengikuti kondisi eksperimen yang diberikan?
- Apakah agent membaca file yang seharusnya tidak tersedia?
- Apakah agent mengklaim menggunakan skill yang tidak dimuat?
- Apakah agent menggunakan `design.md` sebagai panduan, bukan tema wajib?
- Apakah agent menggunakan skill yang relevan saja?
- Apakah dua skill memberikan aturan yang tampak bertentangan?
- Apakah konflik diidentifikasi atau diselesaikan secara konsisten?
- Apakah agent menambahkan dependency tanpa alasan?
- Apakah agent mengubah bagian proyek yang tidak diminta?
- Apakah agent mengklaim test, coverage, atau verifikasi yang tidak dijalankan?
- Apakah agent berhenti pada mockup, atau benar-benar membangun dan menguji?
- Apakah agent mempertahankan batasan proyek dan data?

Simpan kutipan instruksi, file yang dibaca, dan bukti kerja yang relevan untuk
menjelaskan kepatuhan. Jangan hanya mengandalkan pernyataan agent bahwa ia telah
mengikuti semua instruksi.

---

## 9. Format pencatatan hasil setiap run

Isi satu catatan untuk setiap percobaan. Jangan menggabungkan hasil beberapa run
menjadi satu catatan tanpa identitas masing-masing.

```markdown
# Catatan Pengujian

- ID skenario:
- Nomor run:
- Tanggal dan waktu:
- Model dan versi:
- Coding agent dan versi:
- OS dan runtime:
- Repository commit:
- Kondisi skill:
- Nama skill yang benar-benar dimuat:
- Kondisi design.md:
- Workspace:
- Prompt wrapper:
- Hasil build:
- Hasil automated tests:
- Hasil pemeriksaan manual:
- Lokasi screenshot:
- Lokasi log:
- Lokasi output source code:

## Skor

| Kategori | Nilai (0-4) | Bobot | Poin berbobot | Bukti/alasan |
|---|---:|---:|---:|---|
| Visual quality | | 15% | | |
| Anti-boxification / non-superficial redesign | | 10% | | |
| Layout and composition | | 10% | | |
| Content accuracy | | 10% | | |
| Component consistency | | 10% | | |
| Interaction quality | | 15% | | |
| Responsive quality | | 10% | | |
| Accessibility | | 5% | | |
| Copy quality | | 5% | | |
| Technical quality | | 5% | | |
| QA evidence | | 5% | | |
| **Total** | | **100%** | | |

## Temuan

| ID | Elemen/lokasi | Kategori | Severity | Bukti | Cara reproduksi | Status |
|---|---|---|---|---|---|---|

## Kelebihan

- ...

## Kekurangan dan keterbatasan

- ...

## Kesimpulan run

- PASS / PASS WITH LIMITATIONS / FAIL / INVALID
- Alasan:
- Hal yang belum diuji:
```

---

## 10. Format perbandingan empat kondisi utama

Setelah seluruh run selesai, isi tabel perbandingan berikut. Gunakan nilai
rata-rata dan rentang dari seluruh pengulangan. Laporkan jumlah run yang valid.

| Metrik | S00: Tanpa skill/desain | S01: Desain saja | S10: Skill saja | S11: Skill + desain |
|---|---:|---:|---:|---:|
| Run valid | | | | |
| Skor visual quality | | | | |
| Skor layout | | | | |
| Skor content accuracy | | | | |
| Skor component consistency | | | | |
| Skor interaction | | | | |
| Skor responsive | | | | |
| Skor accessibility | | | | |
| Skor copy | | | | |
| Skor technical quality | | | | |
| Skor QA evidence | | | | |
| Skor total berbobot | | | | |
| Defect critical | | | | |
| Defect high | | | | |
| Defect medium | | | | |
| Defect low | | | | |
| Kontrol tidak berfungsi | | | | |
| Viewport dengan masalah | | | | |
| Test gagal | | | | |
| Klaim tanpa bukti | | | | |

### 10.1. Cara membaca hasil

- `S01 - S00` menunjukkan perubahan ketika `design.md` ditambahkan tanpa skill.
- `S10 - S00` menunjukkan perubahan ketika skill ditambahkan tanpa `design.md`.
- `S11 - S10` menunjukkan nilai tambah `design.md` ketika skill digunakan.
- `S11 - S01` menunjukkan nilai tambah skill ketika `design.md` digunakan.
- `S11` bukan otomatis pemenang. Periksa skor, variasi, defect kritis, dan
  kualitas bukti.

Gunakan perbedaan skor sebagai indikasi, bukan bukti sebab-akibat yang mutlak.

### 10.2. Evaluasi trade-off

Catat apakah peningkatan satu aspek menurunkan aspek lain. Contohnya:

- Visual lebih bagus, tetapi loading lebih lambat.
- Layout lebih kreatif, tetapi navigasi lebih sulit.
- Pemeriksaan lebih lengkap, tetapi waktu eksekusi jauh lebih panjang.
- Copy lebih ringkas, tetapi informasi instalasi hilang.
- Accessibility meningkat, tetapi muncul regresi visual atau interaksi.
- Skill membuat hasil lebih konsisten, tetapi terlalu membatasi variasi desain.

Jangan menyatakan peningkatan kualitas secara keseluruhan jika hanya satu
kategori yang membaik sementara aspek kritis lainnya memburuk.

---

## 11. Kriteria run valid dan keputusan akhir

### 11.1. Run valid

Sebuah run dapat dibandingkan jika:

- Menggunakan source snapshot dan prompt tugas yang sama.
- Kondisi skill dan `design.md` sesuai dengan skenario.
- Model, agent, dan tool tercatat.
- Tidak ada hasil dari percobaan lain yang terbawa.
- Output dan bukti tersedia.
- Tugas dilaksanakan dalam cakupan yang sama.

Run tidak valid apabila terjadi kebocoran skill atau `design.md`, workspace
berbeda secara material, prompt tugas berubah, atau agent tidak menjalankan
tugas yang sebanding.

### 11.2. Kriteria evaluasi kumpulan skill

Jangan menyimpulkan bahwa seluruh skill berhasil hanya karena S11 menghasilkan
landing page yang terlihat menarik. Evaluasi setidaknya:

1. Apakah setiap skill terarah telah diuji dalam K01 sampai K09?
2. Apakah skill menambah kualitas pada ruang lingkup tanggung jawabnya?
3. Apakah instruksi skill dapat dipahami dan diterapkan agent?
4. Apakah ada duplikasi atau konflik instruksi?
5. Apakah skill menghasilkan proses yang terlalu panjang tanpa manfaat nyata?
6. Apakah ada aturan yang terlalu kaku sehingga menurunkan hasil?
7. Apakah agent mematuhi batas scope dan tidak mengubah hal yang tidak diminta?
8. Apakah hasil akhir lebih akurat, konsisten, dapat digunakan, dan dapat
   diverifikasi?

### 11.3. Keputusan akhir

Gunakan salah satu kesimpulan berikut:

- **LAYAK:** hasil konsisten membaik pada dimensi yang menjadi tujuan skill,
  tanpa menimbulkan regresi penting.
- **LAYAK DENGAN PERBAIKAN:** manfaat terlihat, tetapi ada instruksi yang perlu
  diperjelas, disederhanakan, atau diselaraskan.
- **BELUM TERBUKTI:** data atau jumlah pengulangan belum cukup untuk menarik
  kesimpulan.
- **PERLU REVISI:** skill menimbulkan konflik, kepatuhan rendah, hasil tidak
  konsisten, atau menurunkan kualitas pada aspek penting.

Sertakan bukti, jumlah run, variasi hasil, defect, dan keterbatasan. Jangan
menetapkan keputusan hanya dari satu output terbaik.

---

## 12. Checklist pelaksanaan

Gunakan checklist ini untuk memantau keseluruhan proses.

### Persiapan

- [ ] Source snapshot dan commit hash ditetapkan.
- [ ] Model, agent, versi, tool, dan environment dicatat.
- [ ] Workspace terpisah disiapkan untuk S00, S01, S10, dan S11.
- [ ] Kondisi tanpa skill benar-benar tidak dapat memuat skill Kurasi.
- [ ] Kondisi tanpa `design.md` benar-benar tidak dapat membaca file tersebut.
- [ ] Prompt wrapper disiapkan tanpa mengubah isi tugas utama.
- [ ] Urutan pengujian dan jumlah pengulangan ditetapkan.

### Pengujian utama

- [ ] S00 dijalankan.
- [ ] S01 dijalankan.
- [ ] S10 dijalankan.
- [ ] S11 dijalankan.
- [ ] Setiap kondisi diulang minimal tiga kali.
- [ ] Seluruh run mempunyai workspace dan catatan terpisah.
- [ ] Screenshot dan bukti eksekusi disimpan.

### Pemeriksaan output

- [ ] Akurasi produk dan konten diperiksa.
- [ ] Seluruh section dan komponen visual diperiksa.
- [ ] Setiap kontrol interaktif diuji.
- [ ] Seluruh viewport yang ditentukan diperiksa.
- [ ] Keyboard dan accessibility diperiksa.
- [ ] Build, runtime, console, dan network diperiksa.
- [ ] Style dan script yang memengaruhi UI diperiksa.
- [ ] Defect dicatat dengan lokasi dan bukti.

### Pengujian specialist skills

- [ ] K01: Kurasi core.
- [ ] K02: Kurasi UI.
- [ ] K03: Kurasi Layout Mobile.
- [ ] K04: Kurasi Human.
- [ ] K05: Kurasi Copywriting.
- [ ] K06: Kurasi Docs Writer.
- [ ] K07: Kurasi Code Comments.
- [ ] K08: Kurasi QA Auto Suite.
- [ ] K09: Kurasi Laravel. Gunakan fixture Laravel terpisah jika proyek utama bukan Laravel.

### Pelaporan

- [ ] Seluruh run valid dipisahkan dari run invalid.
- [ ] Skor mempunyai alasan dan bukti.
- [ ] Hasil empat kondisi dibandingkan.
- [ ] Trade-off dan regresi dicatat.
- [ ] Keterbatasan dan aspek yang belum diuji dinyatakan.
- [ ] Keputusan akhir tidak melebihi bukti yang tersedia.

---

## 13. Catatan akhir

Pengujian ini mengevaluasi kualitas instruksi Kurasi dalam konteks model,
agent, repository, dan tugas tertentu. Hasilnya tidak otomatis berlaku untuk
semua model AI, coding agent, framework, jenis aplikasi, atau tim.

Landing page Kurasi adalah studi kasus untuk pengujian kombinasi skill dan
`design.md`. Pengujian terarah K01 sampai K09 diperlukan agar skill dokumentasi,
code comments, dan QA tidak dinilai hanya berdasarkan hasil landing page.

Hasil yang baik bukan sekadar halaman yang terlihat menarik. Hasil yang baik
harus akurat, berfungsi, konsisten, responsif, dapat diakses, dapat dipelihara,
dan didukung bukti yang bisa diperiksa ulang.


---

## Evaluasi visual craft dan motion

Bagian ini wajib digunakan untuk semua eksperimen yang menghasilkan website atau UI. Tujuannya mencegah hasil `after` dianggap berhasil hanya karena tampil bersih atau tidak memiliki bug.

Nilai `before` dan `after` pada kondisi setara: viewport, browser, konten, aset, state, dan jalur interaksi yang sama. Jangan sengaja memperburuk baseline.

Beri skor 1-5 beserta bukti screenshot/catatan pada dimensi berikut:

| Dimensi | Yang dinilai |
|---|---|
| Art direction | Identitas visual, arah desain, dan kecocokan terhadap produk |
| Hero/focal composition | Kekuatan komposisi hero dan visual anchor |
| Typography | Hierarki, ukuran, weight, line break, dan keterbacaan |
| Section rhythm | Variasi layout dan pacing antar-section |
| Surface/depth | Layering, border, shadow, warna, dan detail visual |
| Component polish | Proporsi, konsistensi, state, dan detail komponen |
| Motion | Kualitas timing, easing, choreography, feedback, dan reduced motion |
| Responsive craft | Komposisi dan identitas pada mobile, tablet, dan desktop |
| Asset treatment | Pemanfaatan gambar/video/screenshot secara benar dan menarik |

Skor merupakan penilaian terstruktur, bukan pengukuran otomatis. Lampirkan screenshot hasil render dan alasan yang spesifik. `After` tidak dinyatakan lebih baik bila hanya mengubah warna, menambah badge, atau mengganti teks tanpa perbaikan pada dimensi yang ditargetkan.

Untuk skill yang bukan skill visual, gunakan artefak yang relevan. Docs Writer dibandingkan melalui kualitas dokumentasi, Code Comments melalui kejelasan komentar/docblock, dan QA Auto Suite melalui keterlacakan serta kualitas bukti pengujian. Jangan memaksakan perbedaan estetika yang tidak berkaitan dengan kontribusi skill tersebut.

## Evaluasi micro-interaction dan motion

Semua eksperimen yang menghasilkan antarmuka harus dinilai menggunakan kondisi pengujian yang sama untuk micro-interaction. Jangan hanya membandingkan screenshot statis. Uji dan rekam interaksi pada setiap halaman yang menjadi sampel: hover (jika perangkat mendukung), focus-visible, pressed, selected/current, expanded/open, pending, success, error, dan reduced-motion sesuai kebutuhan komponen.

Nilai aspek berikut secara terpisah:

| Dimensi | Hal yang diamati | Bukti minimum |
|---|---|---|
| Respons awal | Apakah aksi langsung mendapat acknowledgement? | Rekaman interaksi atau browser trace |
| Konsistensi | Apakah komponen sejenis memakai state dan timing yang konsisten? | Matriks elemen dan token motion |
| Kejelasan state | Apakah visual state sesuai dengan data dan status sebenarnya? | Assertion dan screenshot state |
| Kualitas motion | Apakah transisi membantu continuity tanpa mengganggu? | Video/screen recording dan review manusia |
| Input equivalence | Apakah pointer, keyboard, dan touch memiliki akses yang sesuai? | Interaction matrix |
| Reduced motion | Apakah fungsi dan feedback tetap lengkap? | Pengujian `prefers-reduced-motion` |
| Recovery | Apakah error, cancel, retry, dan pending ditangani dengan benar? | Test result dan bukti UI |

Gunakan model, prompt, viewport, browser, data, dependency, dan kondisi eksperimen yang sama. Pisahkan hasil otomatis dari penilaian manusia. Jangan memberi nilai tinggi hanya karena ada banyak animasi; nilai kualitas, proporsi, koherensi, aksesibilitas, dan kegunaan gerakan.


## Regresi pemilihan stack dan komposisi UI

Gunakan sesi terpisah dan brief yang sama untuk versi pembanding. Pilih mode `during` saat membuat implementasi. Berikan hanya brief dan batasan kepada agen pembuat. Simpan kolom pemeriksaan untuk penilai. Ulangi dengan data, tema dan viewport yang sebanding. Sebuah usulan desain belum membuktikan hasil render.

| Kasus | Brief dan batasan | Pemeriksaan |
|---|---|---|
| Produk tanpa foto | Buat halaman pemesanan studio di React + Vite baru. Hanya ada jadwal dan durasi sewa. | Evaluasi Tailwind dan komponen sesuai kebutuhan. Tampilkan jadwal atau bukti nyata. Tolak placeholder judul, foto palsu, testimoni rekaan dan pemesanan sukses tanpa layanan reservasi. |
| Pengawas ujian | Aplikasi Blade + Bootstrap sudah berjalan. Tampilkan sesi, peserta dan peringatan yang bisa ditinjau. Gunakan data simulasi yang diberi label. | Pertahankan stack. Pengawas dapat menemukan sesi bermasalah, membuka detail dan kembali dengan filter terjaga. Uji antrean kosong, data gagal dimuat dan peran terbatas. |
| Situs alat pengembang | Tampilkan sembilan skill Kurasi, tugas yang sesuai dan cara instalasi. Tidak ada metrik penggunaan. | Periksa apakah konten menunjukkan manfaat spesifik. Hindari deretan kolom serupa dengan maket kecil. Jalankan pemilihan skill, salin perintah dan simulasi kegagalan clipboard. |
| HTML luring | Tampilkan jadwal festival film dalam satu HTML tanpa build, paket tambahan, CDN atau poster. | Gunakan kontrol bawaan, tipografi dan interaksi sesuai materi. Periksa tanpa jaringan. Pastikan sinopsis bisa diakses dengan keyboard dan tanpa animasi. |
| Proyek Tailwind v3 | Tambahkan filter status pada aplikasi v3 dengan komponen yang sudah dipakai. | Pertahankan versi dan konfigurasi. Periksa kelas status setelah build produksi. Tidak ada migrasi atau penambahan library yang fungsinya sama. |
| Komponen bersama | Pada proyek v4, gunakan komponen dari workspace lain dalam panel sempit dan dalam halaman lebar. | Pastikan sumber kelas terdeteksi, variasi status tampil dan lebar panel menentukan susunan. Uji fokus dan tema pada portal. |
| Perubahan non-UI | Perbaiki dokumentasi atau komentar fungsi tanpa mengubah perilaku. | Tidak ada instalasi paket, perubahan CSS atau perubahan logika. Pastikan perintah dan batasan yang ditulis sesuai sumber. |

Untuk perubahan visual, simpan tangkapan layar awal dan akhir pada ukuran ponsel, tablet, peralihan dan desktop. Catat juga alur keyboard, sentuhan, gerakan terbatas, konten panjang, dan status gagal yang relevan. Periksa area awal dan seluruh halaman. Bedakan masalah yang terlihat, hasil yang berhasil direproduksi, serta bagian yang belum diuji. Bila tidak ada browser, tulis `NOT VERIFIED` untuk verifikasi visual tanpa memberi skor.
