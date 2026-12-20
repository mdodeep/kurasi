# Build Kurasi landing pages and per-skill comparison experiments

> Prompt untuk AI coding agent. Jalankan prompt ini dari root repository Kurasi atau dari workspace yang berisi repository, prompt, dan aset Kurasi.

## Peran dan tujuan

Untuk kualitas visual landing page, gunakan `skills/kurasi-ui/references/landing-page-and-marketing-site-design.md`. Untuk anatomi elemen individual, gunakan `skills/kurasi-ui/references/context-designed-component-craft.md`. Setiap hero, card, form, CTA, navigation, service/project item, dan elemen proof harus dirancang sesuai fungsi dan konteksnya; jangan memakai pola generik yang hanya mengganti teks, warna, atau icon.

Bertindaklah sebagai senior product designer, UI/UX designer, frontend engineer, accessibility specialist, test engineer, dan experiment coordinator. Bangun **sekumpulan landing page Kurasi untuk pengujian before/after per skill**, bukan hanya satu halaman di root proyek.

Seluruh hasil eksperimen wajib dipisahkan berdasarkan kategori skill di dalam folder root bernama `kategori/`. Setiap kategori mempunyai implementasi `before` dan `after` sendiri, laporan perbandingan, bukti hasil render, dan metadata kondisi eksperimen. Buat juga satu halaman indeks di `kategori/index.html` agar semua hasil dapat dibuka dan dibandingkan dari satu tempat.

Hasil akhir harus benar-benar dapat dijalankan. Jangan hanya membuat mockup, screenshot statis, atau folder kosong. Setiap direktori `before/` dan `after/` harus berisi implementasi halaman yang dapat dipreview, file pendukung yang diperlukan, bukti hasil render, serta manifest yang menjelaskan kondisi pembuatannya.

Semua varian menggunakan brief konten, aset, `design.md`, data produk, dan lingkungan dasar yang sama. Variabel yang dibedakan hanyalah skill Kurasi yang diaktifkan sesuai matriks eksperimen pada bagian berikutnya. Dengan demikian, hasil before/after dapat dibandingkan secara lebih adil.

Landing page pada setiap varian harus menjawab pertanyaan berikut tanpa membuat pengunjung menebak:

1. Apa itu Kurasi?
2. Masalah apa yang ingin dibantu Kurasi?
3. Bagaimana Kurasi bekerja dan bagaimana cara menggunakannya?
4. Apa perbedaan pendekatan kerja tanpa Kurasi dan dengan Kurasi?
5. Apa fungsi masing-masing skill?
6. Seperti apa contoh hasil sebelum dan sesudah menggunakan setiap skill?
7. Bagaimana cara memasang seluruh skill atau hanya skill tertentu?
8. Apa yang bukan merupakan fungsi atau jaminan Kurasi?

Jangan mengklaim Kurasi otomatis menjamin software bebas bug, aman, aksesibel, atau selalu menghasilkan desain sempurna. Kurasi menyediakan instruksi dan alur kerja; agent tetap harus memeriksa proyek, menerapkan instruksi yang relevan, menjalankan pengujian, dan melaporkan bukti.

---

### Keputusan yang berlaku untuk semua varian

Tentukan stack dasar sekali sebelum membandingkan varian. Untuk web baru tanpa sistem styling, prioritaskan Tailwind CSS bila kompatibel. Pertahankan stack yang sudah mapan dan batasan tanpa build. Pertimbangkan pustaka komponen yang sesuai untuk interaksi kompleks. Catat keputusan dan gunakan versi, aset, data, serta batasan yang sama pada kedua sisi perbandingan.

Pisahkan contoh yang perlu dihindari dari acuan yang ingin dicapai. Periksa apakah pengunjung dapat memilih skill dan menemukan perintah yang sesuai. Tolak teks instruksi yang masih tampil, bingkai aset kosong, dan pengulangan dua kolom yang mengaburkan alur. Tinjau hasil render dan jalankan aksi utama pada setiap varian. Jangan memuat panduan khusus milik varian lain.

## 1. Skill loading dan aturan eksperimen per kategori

**Jangan memuat seluruh skill Kurasi untuk semua varian.** Tujuan folder kategori adalah membandingkan kontribusi skill tertentu. Setiap varian harus dibuat dalam konteks yang terisolasi dan hanya memuat skill yang ditentukan pada matriks.

### 1.1. Daftar skill yang menjadi kategori

Gunakan slug folder yang sama persis dengan nama skill aktual pada repository:

- `kurasi`
- `kurasi-ui`
- `kurasi-layoutmobile`
- `kurasi-human`
- `kurasi-copywriting`
- `kurasi-docs-writer`
- `kurasi-code-comments`
- `kurasi-qa-auto-suite`
- `kurasi-laravel`

Periksa repository aktual. Jika ada skill baru atau slug berubah, perbarui matriks, nama folder, README hasil eksperimen, dan halaman indeks. Jangan membuat kategori untuk skill yang tidak ditemukan.

### 1.2. Matriks before/after wajib

Gunakan matriks berikut. Makna `before` pada kategori spesialis adalah **baseline tanpa skill spesialis tersebut**, bukan selalu tanpa seluruh Kurasi. Cara ini mengukur tambahan kontribusi skill spesialis di atas Core.

| Folder kategori | Kondisi `before` | Kondisi `after` | Fokus perbandingan utama |
|---|---|---|---|
| `kategori/kurasi/` | Tanpa skill Kurasi apa pun | Hanya `kurasi` Core | Dampak aturan inti, design direction, purpose checks, dan quality gate. |
| `kategori/kurasi-ui/` | `kurasi` Core saja | `kurasi` + `kurasi-ui` | Tambahan dampak pada UI/UX, komposisi, design system, komponen, branding, dan konsistensi visual. |
| `kategori/kurasi-layoutmobile/` | `kurasi` Core saja | `kurasi` + `kurasi-layoutmobile` | Tambahan dampak pada responsive layout, reflow, breakpoint, navigation, dan touch behavior. |
| `kategori/kurasi-human/` | `kurasi` Core saja | `kurasi` + `kurasi-human` | Tambahan dampak pada accessibility, semantics, contrast, keyboard, focus, dan feedback. |
| `kategori/kurasi-copywriting/` | `kurasi` Core saja | `kurasi` + `kurasi-copywriting` | Tambahan dampak pada headline, microcopy, CTA, tone, dan kualitas teks. |
| `kategori/kurasi-docs-writer/` | `kurasi` Core saja | `kurasi` + `kurasi-docs-writer` | Tambahan dampak pada README, petunjuk penggunaan, struktur, akurasi, dan dokumentasi hasil. |
| `kategori/kurasi-code-comments/` | `kurasi` Core saja | `kurasi` + `kurasi-code-comments` | Tambahan dampak pada inline comments, docblocks, docstrings, dan komentar sumber. |
| `kategori/kurasi-qa-auto-suite/` | `kurasi` Core saja | `kurasi` + `kurasi-qa-auto-suite` | Tambahan dampak pada inventaris, pengujian satu per satu, evidence, defect tracking, dan laporan QA/QC. |
| `kategori/kurasi-laravel/` | Proyek Laravel yang sama tanpa skill Laravel Kurasi | Proyek Laravel yang sama + `kurasi-laravel` | Tambahan dampak pada struktur Laravel, batas layer, validasi, Eloquent, data integrity, authorization, keamanan, test, dan maintainability. Bukti utama berupa code diff dan hasil test, bukan perubahan visual buatan. |
| `kategori/kurasi-all/` | Tanpa skill Kurasi apa pun | Seluruh skill Kurasi yang tersedia | Perbandingan paket Kurasi secara keseluruhan terhadap baseline tanpa skill. |

Buat kategori `kurasi-all` apabila seluruh skill yang tercantum tersedia. Ini adalah eksperimen paket lengkap, bukan skill tersendiri. Jika satu atau lebih skill tidak tersedia, buat kategori tersebut hanya jika masih ada nilai pengujian yang jelas, lalu tandai sebagai parsial dan jangan mengaku telah mengaktifkan seluruh skill. Catat daftar skill aktual yang dimuat.

Jika seluruh sembilan skill tersedia, targetkan sepuluh kategori eksperimen: sembilan kategori individual dan satu kategori `kurasi-all`. Artinya, ada hingga 20 halaman varian (`before` dan `after` untuk setiap kategori), ditambah halaman indeks dan halaman perbandingan. Jangan mengurangi jumlah varian secara diam-diam. Jika kapasitas atau tool tidak cukup, selesaikan sebanyak yang dapat dilakukan dan tandai sisanya `BLOCKED` atau `NOT RUN`.

### 1.3. Aturan isolasi varian

Untuk setiap kategori:

1. Jalankan varian `before` dan `after` dari snapshot repository yang sama.
2. Gunakan brief, prompt, `design.md`, aset, data, dependency, versi runtime, dan konfigurasi yang sama.
3. Jangan menggunakan output `after` sebagai starting point untuk kategori lain.
4. Jangan membawa konteks percakapan, catatan keputusan, atau hasil implementasi dari varian lain ke eksperimen baru, kecuali informasi umum yang memang menjadi input bersama.
5. Jangan memuat skill target pada varian `before`.
6. Pada `after` kategori spesialis, muat Core dan hanya satu skill spesialis target. Jangan memuat spesialis lain.
7. Pada `after` kategori `kurasi`, muat Core saja. Pada `after` kategori `kurasi-all`, muat seluruh skill yang tersedia.
8. Jika agent mendukung subagent atau parallel worktree, jalankan kategori dalam workspace/branch terpisah. Jika tidak, jalankan secara berurutan dengan memulihkan snapshot bersih sebelum setiap varian.
9. Jangan membiarkan dua agent menulis ke folder output atau file konfigurasi yang sama secara bersamaan.
10. Jika skill tidak benar-benar dapat dimuat atau konteks tidak dapat diisolasi, tandai eksperimen `BLOCKED`; jangan berpura-pura bahwa skill telah aktif.

### 1.4. Kendali variabel dan keterbatasan eksperimen

- Gunakan isi `build-kurasi-landing.md` yang sama untuk seluruh varian.
- Gunakan `design.md` yang sama pada `before` dan `after` untuk setiap pasangan. Jika `design.md` tidak tersedia, gunakan kondisi tanpa file tersebut pada seluruh varian dan catat hal ini.
- Gunakan file aset yang sama, termasuk `bg.mp4`, `bg.jpg`, dan screenshot `assets/before-after/`.
- Pertahankan toolchain, dependency, viewport uji, dan instruksi build yang sama.
- Catat agent/model/version jika diketahui. Jangan mengarang metadata yang tidak dapat diperiksa.
- Bila ada perbedaan lingkungan yang tidak dapat dihindari, catat sebagai confounding factor pada laporan.
- Hasil ini merupakan perbandingan terkontrol pada brief dan lingkungan yang digunakan, bukan bukti ilmiah bahwa skill akan menghasilkan dampak identik pada semua proyek atau model.
- Brief utama ini sendiri berisi kebutuhan produk dan kriteria kualitas yang cukup rinci. Karena brief tersebut sama pada semua varian, hasil eksperimen mengukur **nilai tambahan skill di atas brief yang sama**, bukan membandingkan skill dengan model yang sama sekali tidak diberi instruksi. Jangan menyebut baseline sebagai hasil AI tanpa arahan sama sekali.
- Untuk kategori spesialis, label `before` berarti Core-only dan `after` berarti Core + spesialis. Hanya kategori `kurasi` dan `kurasi-all` yang menggunakan baseline tanpa skill Kurasi sama sekali. Jelaskan ini secara jelas pada hub agar pengunjung tidak salah menafsirkan hasil.

### 1.4.1. Standar perbedaan yang bermakna antara before dan after

- `Before` harus merupakan baseline yang wajar, lengkap secara fungsi, dan tidak sengaja dibuat buruk. Jangan menambahkan bug, merusak layout, menghapus asset, atau membuat copy palsu hanya untuk menciptakan kontras.
- `After` harus menunjukkan peningkatan yang dapat diamati sesuai tanggung jawab skill. Untuk skill UI, peningkatan dapat berupa art direction, hierarchy, composition, typography, media treatment, component polish, responsiveness, dan motion. Untuk skill non-visual, tampilkan kontribusi pada artefak yang tepat.
- `After` tidak boleh identik dengan `before` hanya karena agent mempertahankan template atau tidak benar-benar menerapkan aturan skill. Jika hasilnya tidak berubah pada dimensi yang diharapkan, catat sebagai hasil eksperimen yang tidak menunjukkan improvement dan jelaskan penyebabnya.
- Jangan memaksa semua after memiliki gaya visual yang sama. Setiap kategori harus tetap mengikuti tanggung jawab skill dan konteks artefak yang diuji.

### 1.5. Perbedaan screenshot referensi dan output eksperimen


Ada dua jenis before/after yang tidak boleh tercampur:

1. **Screenshot referensi dari pengguna:** file `assets/before-after/{skill-slug}/before.jpg` dan `after.jpg`. File ini ditampilkan di dalam landing page sebagai contoh visual yang disediakan pengguna. Perlakukan sebagai input read-only.
2. **Hasil eksperimen yang dihasilkan agent:** halaman yang benar-benar dibangun di `kategori/{skill-slug}/before/` dan `kategori/{skill-slug}/after/`. Ini adalah output implementasi dari dua kondisi skill.

Jangan menggunakan screenshot referensi sebagai pengganti halaman hasil eksperimen. Jangan mengambil screenshot dari hasil `after` lalu menamainya sebagai aset `after.jpg` sumber. Jangan mengubah atau menimpa screenshot input.

---

## 2. Aturan sumber kebenaran dan akurasi produk

Gunakan repository aktual sebagai sumber kebenaran. Sebelum menulis copy atau membuat section:

1. Periksa `README.md` versi terbaru.
2. Periksa seluruh direktori `skills/` dan frontmatter setiap `SKILL.md`.
3. Catat nama skill, deskripsi, tanggung jawab, dan file pendukung yang benar-benar tersedia.
4. Periksa `GITHUB_METADATA.md`, `DESCRIPTION.txt`, `LICENSE`, dan `THIRD_PARTY_NOTICES.md` jika tersedia.
5. Verifikasi perintah instalasi dari README atau dokumentasi repository yang aktual.
6. Jangan mengandalkan ringkasan percakapan apabila isi repository yang aktual menunjukkan informasi berbeda.

### Fakta dasar produk

Gunakan fakta berikut selama masih sesuai dengan repository yang diperiksa:

- Nama produk: **Kurasi**.
- Repository: `https://github.com/mdodeep/kurasi`.
- Author dan maintainer: `mdodeep`.
- Kurasi adalah kumpulan instruksi modular untuk AI coding agent.
- Kurasi membantu agent bekerja lebih terarah ketika memeriksa, merencanakan, membangun, mengubah, meninjau, mendokumentasikan, dan menguji software.
- Kurasi bukan framework CSS, UI component library, prebuilt admin template, frontend runtime, atau aplikasi yang langsung mengubah proyek setelah diinstal.
- Skill bersifat modular. Pengguna dapat memasang semua skill atau memilih skill sesuai kebutuhan.
- Kurasi tidak menetapkan satu visual style, framework, bahasa pemrograman, atau test runner untuk semua proyek.
- Instruksi Kurasi bukan bukti bahwa pekerjaan telah selesai. Agent tetap perlu menjalankan pemeriksaan yang relevan dan melaporkan hasil aktual.

Periksa apakah jumlah skill masih sembilan. Jika repository berubah, ikuti jumlah dan daftar skill aktual. Jangan menulis angka yang sudah kedaluwarsa.

### Sembilan skill yang saat ini diharapkan

Gunakan deskripsi aktual dari frontmatter dan isi `SKILL.md`. Ringkasan tujuan yang diharapkan:

| Skill | Fungsi yang ditampilkan di landing page |
|---|---|
| `kurasi` | Core workflow, design direction, purpose checks, quality tiers, dan delivery gate untuk pekerjaan interface. |
| `kurasi-ui` | UI/UX composition, visual consistency, design system, branding, komponen, dependency selection, dan frontend interaction. |
| `kurasi-layoutmobile` | Responsive layout, content-driven breakpoints, reflow, mobile navigation, touch behavior, dan overflow. |
| `kurasi-human` | Accessibility, WCAG guidance, keyboard, screen reader, focus, semantics, forms, motion, zoom, dan contrast checker. |
| `kurasi-copywriting` | Product voice, UI microcopy, messaging, localization, CTA, factual claims, dan kualitas tulisan. |
| `kurasi-docs-writer` | Dokumentasi teknis, README, tutorial, guide, Markdown, source verification, dan maintenance. |
| `kurasi-code-comments` | Inline comments, block comments, docblocks, docstrings, API documentation comments, TODO markers, dan tooling directives. |
| `kurasi-qa-auto-suite` | Feature inventory, test planning, UI element inventory, visual audit, interaction testing, style/script audit, backend/API/database/security testing, regression, dan evidence-based reporting. |
| `kurasi-laravel` | Laravel version awareness, conventional architecture, routes, Form Requests, Eloquent, migrations, authorization, security, API, queues, tests, performance, and deployment. |

Jika nama, jumlah, atau cakupan skill aktual berbeda, perbarui tabel dan seluruh landing page berdasarkan repository. Jangan menampilkan skill yang tidak ada.

### Hindari klaim yang tidak terbukti

Jangan mengarang:

- Jumlah pengguna, instalasi, unduhan, organisasi, atau repository yang memakai Kurasi.
- Persentase peningkatan produktivitas, conversion, kualitas, atau pengurangan bug.
- Testimoni, nama pelanggan, logo perusahaan, endorsement, penghargaan, atau rating.
- Sertifikasi keamanan, kepatuhan, jaminan kompatibilitas, atau hasil benchmark.
- Fitur, integrasi, command, atau dukungan coding agent yang tidak dapat diverifikasi.

Jumlah skill yang benar-benar ada di repository boleh disebutkan. Jangan membuat statistik dekoratif hanya agar halaman terlihat penuh.

### 2.1. Struktur output folder `kategori/`

Semua hasil implementasi varian wajib disimpan di dalam folder root `kategori/`. Jangan menaruh halaman eksperimen langsung di root repository dan jangan mencampur source code varian dengan folder skill Kurasi.

Gunakan struktur berikut sebagai target. Sesuaikan file teknis di dalam setiap `before/` dan `after/` dengan stack yang benar-benar dipakai, tetapi pertahankan struktur kategori dan pemisahan varian:

```text
kategori/
├── index.html                         # Hub semua eksperimen dan perbandingan
├── README.md                          # Panduan menjalankan dan membaca hasil
├── experiment-manifest.json           # Daftar eksperimen, skill, dan status
├── shared/
│   ├── asset-manifest.json             # Aset input yang dipakai bersama
│   └── experiment-config.json          # Variabel bersama dan viewport uji
│
├── kurasi/
│   ├── before/                         # Landing page tanpa Kurasi Core
│   │   ├── index.html                  # Entry halaman atau entry app
│   │   ├── ...                         # CSS, JS, komponen, dan aset yang diperlukan
│   │   ├── evidence/                   # Screenshot hasil render dan log relevan
│   │   └── run-manifest.json           # Kondisi run dan skill yang dimuat
│   ├── after/                          # Landing page dengan Kurasi Core
│   │   ├── index.html
│   │   ├── ...
│   │   ├── evidence/
│   │   └── run-manifest.json
│   ├── comparison.html                 # Preview before vs after
│   └── report.md                       # Analisis perbandingan kategori
│
├── kurasi-ui/                          # Pola struktur yang sama
├── kurasi-layoutmobile/                # Pola struktur yang sama
├── kurasi-human/                       # Pola struktur yang sama
├── kurasi-copywriting/                 # Pola struktur yang sama
├── kurasi-docs-writer/                 # Pola struktur yang sama
├── kurasi-code-comments/               # Pola struktur yang sama
├── kurasi-qa-auto-suite/               # Pola struktur yang sama
├── kurasi-laravel/                     # Bukti backend Laravel dan laporan teknis
└── kurasi-all/                         # Opsional: tanpa skill vs seluruh skill
```

Ketentuan struktur:

- `kategori/index.html` adalah halaman indeks eksperimen. Tampilkan seluruh kategori yang dibuat, status `before`/`after`, link preview, link comparison, dan status kelengkapan bukti.
- Setiap folder skill memiliki `before/`, `after/`, `comparison.html`, dan `report.md`.
- Setiap `before/` dan `after/` harus berisi halaman yang benar-benar dapat dijalankan, bukan hanya screenshot atau catatan.
- Setiap varian menyimpan screenshot render pada ukuran viewport yang sama agar dapat dibandingkan.
- `run-manifest.json` mencatat kondisi skill, input, waktu, commit, toolchain, dan batasan yang diketahui.
- `report.md` menjelaskan apa yang berubah, bukti yang mendukung, hal yang tidak berubah, defect, dan keterbatasan.
- `shared/` hanya berisi manifest dan konfigurasi bersama. Jangan menaruh source implementation yang membuat dua varian diam-diam memakai komponen berbeda tanpa tercatat.
- Aset input boleh dirujuk dari root repository dengan path yang valid. Jika hasil harus berdiri sendiri, salin hanya aset yang diperlukan ke direktori varian tanpa mengubah sumber aslinya dan catat asalnya.
- Jika aplikasi menggunakan framework/build tool, atur entry/build agar semua varian dapat dipreview secara terpisah tanpa saling menimpa. Jangan membuat `package.json` dan `node_modules` terpisah untuk setiap varian kecuali memang diwajibkan arsitektur proyek.
- Jika repository tidak memiliki aplikasi frontend, buat implementasi yang dapat dijalankan dengan cara paling sederhana dan terdokumentasi. Jangan mengubah direktori `skills/` atau file skill sumber.

### 2.2. Reproducibility dan baseline

- Buat baseline bersih sebelum mulai membuat varian. Catat commit Git atau snapshot sumber yang dipakai.
- Untuk kategori spesialis, buat kondisi `before` dengan Core saja, kemudian buat `after` dengan Core + spesialis target.
- Untuk kategori `kurasi`, baseline `before` tidak memuat skill Kurasi apa pun; `after` memuat Core.
- Untuk `kurasi-all`, `before` tidak memuat skill Kurasi apa pun; `after` memuat seluruh skill yang tersedia.
- Bila satu baseline yang sama disalin ke beberapa folder `before`, pastikan source salinan tersebut identik. Catat checksum atau bukti kesamaan bila tool tersedia.
- Jangan sengaja membuat versi `before` menjadi buruk, menghapus fitur, menambahkan bug, atau memberi desain jelek. `Before` harus merupakan hasil alami dari model pada brief yang sama tanpa skill target.
- Jangan mempercantik `after` secara manual di luar instruksi skill yang sedang diuji. Semua perubahan setelah run harus dicatat sebagai perbaikan pasca-eksperimen, bukan bagian dari hasil eksperimen awal.
- Simpan hasil awal dan hasil setelah perbaikan secara terpisah agar bukti eksperimen tidak tertimpa.

### 2.3. Kebutuhan khusus kategori non-visual

Tidak semua skill dirancang untuk mengubah tampilan. Jangan memaksakan perbedaan visual palsu hanya agar setiap kategori tampak berbeda.

- `kurasi-docs-writer`: bandingkan README, panduan menjalankan, struktur dokumentasi, akurasi command, link, dan kejelasan instruksi. Sertakan artifact dokumentasi atau diff.
- `kurasi-code-comments`: bandingkan komentar, docblocks, docstrings, dan tooling directives pada source. Jangan mengubah executable code untuk menciptakan perbedaan. Sertakan comment audit atau diff.
- `kurasi-qa-auto-suite`: bandingkan inventory, test plan, test execution, UI audit, evidence, defect list, dan QA report. Jangan menganggap tampilan berbeda sebagai syarat keberhasilan skill QA.
- `kurasi-laravel`: bandingkan struktur proyek, route/controller/request boundaries, policy, model dan relationship, migration, query, transaksi, security, tests, serta maintainability. Jika target project bukan Laravel, gunakan fixture Laravel terpisah yang identik untuk before/after atau tandai `N/A`; jangan mengubah stack proyek utama secara paksa. Jangan membuat perbedaan visual palsu.
- Untuk kategori lain, gunakan evidence visual dan fungsional yang relevan dengan spesialisasinya.

`comparison.html` dan `report.md` harus menunjukkan jenis bukti yang tepat. Jika visual before/after hampir sama tetapi artefak dokumentasi, komentar, atau QA berbeda, jelaskan secara jujur.

---

## 3. Pemeriksaan aset dan instruksi media

Aset yang diberikan pengguna adalah bagian dari brief. Jangan mengabaikan aset yang sudah tersedia lalu menggantinya dengan gambar generik, ilustrasi AI, atau stock media.

Sebelum menentukan layout, periksa:

1. Semua attachment yang tersedia di chat saat ini.
2. Instruksi tertulis yang menyertai setiap attachment.
3. File yang tersedia pada root proyek dan direktori `assets/`, `public/`, `static/`, `resources/`, atau direktori media lain yang digunakan proyek.
4. Isi aktual file, bukan hanya nama atau ekstensi.
5. Dimensi, rasio aspek, durasi video, orientasi, resolusi, transparansi, frame composition, dan audio track jika relevan.

Jangan mengasumsikan attachment chat otomatis sudah berada di filesystem proyek. Jika file tidak dapat diakses oleh coding agent, jelaskan kendalanya. Jangan mengarang path atau isi media.

### 3.1. Deteksi background hero

Cari file dengan nama persis berikut, termasuk pada lokasi aset proyek yang relevan:

- `bg.mp4`
- `bg.jpg`

Periksa juga attachment chat yang memiliki nama tersebut. Cocokkan nama, isi, dan instruksi pengguna sebelum digunakan.

Buat keputusan berdasarkan kondisi aktual:

| Kondisi aset | Perlakuan |
|---|---|
| Hanya `bg.mp4` tersedia | Gunakan video tersebut sebagai media utama hero full-bleed/full-screen. |
| Hanya `bg.jpg` tersedia | Gunakan gambar tersebut sebagai background atau visual utama hero dengan crop responsif. |
| `bg.mp4` dan `bg.jpg` tersedia | Gunakan `bg.mp4` sebagai media utama video hero dan `bg.jpg` sebagai poster/fallback image jika isi serta komposisinya sesuai. |
| Keduanya tidak tersedia | Jangan membuat seolah-olah file tersedia. Bangun hero menggunakan tipografi, warna, komposisi, atau aset produk lain yang benar-benar tersedia dan relevan. |
| File tersedia tetapi rusak/tidak kompatibel | Catat masalahnya, jangan diam-diam menggantinya dengan media yang tidak berkaitan. Gunakan fallback yang jujur. |

**Penempatan `bg.mp4`:**

- Gunakan sebagai lapisan media utama pada hero section, bukan thumbnail kecil atau dekorasi di section lain.
- Interpretasikan “header/hero” sebagai hero area besar atau full viewport, dengan navigasi diletakkan di atas/di area yang tetap mudah dibaca. Jangan mengubah seluruh navigation bar menjadi video.
- Gunakan elemen `<video>` yang sesuai, misalnya `autoplay`, `muted`, `playsinline`, dan `loop` hanya jika perilaku tersebut sesuai dengan desain serta aksesibilitas.
- Sediakan `poster` dari `bg.jpg` jika file tersedia dan layak digunakan.
- Periksa focal point, crop, keterbacaan teks, dan posisi objek pada desktop serta mobile.
- Tambahkan overlay/scrim hanya sejauh diperlukan untuk menjaga kontras. Jangan menutupi media dengan gradient tebal tanpa alasan.
- Jangan mengasumsikan video mempunyai audio yang perlu dimainkan. Video background dekoratif harus muted.
- Hormati `prefers-reduced-motion`. Pada reduced motion, jangan memaksa video bergerak otomatis; tampilkan poster atau fallback statis.
- Sediakan kontrol pause/resume yang terlihat dan dapat diakses apabila video bergerak terus-menerus. Pastikan kontrol benar-benar bekerja.
- Sediakan fallback bila video gagal dimuat atau browser tidak mendukung formatnya.
- Jangan membuat background video menghalangi navigasi, CTA, atau pembacaan konten.
- Beri ukuran/aspect ratio atau reservasi ruang agar media tidak menyebabkan layout shift.

**Penempatan `bg.jpg`:**

- Gunakan sebagai hero background/visual utama.
- Pertahankan focal point penting; gunakan `object-fit: cover` dan `object-position` yang diuji pada tiap breakpoint.
- Jangan mengubah gambar menjadi crop yang menghilangkan subjek utama.
- Sediakan overlay hanya jika dibutuhkan untuk keterbacaan.
- Gunakan alt text yang sesuai jika gambar menyampaikan informasi. Jika murni dekoratif sebagai background CSS, jangan menggandakan pembacaan screen reader.

### 3.2. Deteksi screenshot before/after untuk setiap skill

Cari aset pada struktur path berikut:

```text
assets/
└── before-after/
    ├── kurasi/
    │   ├── before.jpg
    │   └── after.jpg
    ├── kurasi-ui/
    │   ├── before.jpg
    │   └── after.jpg
    ├── kurasi-layoutmobile/
    │   ├── before.jpg
    │   └── after.jpg
    ├── kurasi-human/
    │   ├── before.jpg
    │   └── after.jpg
    ├── kurasi-copywriting/
    │   ├── before.jpg
    │   └── after.jpg
    ├── kurasi-docs-writer/
    │   ├── before.jpg
    │   └── after.jpg
    ├── kurasi-code-comments/
    │   ├── before.jpg
    │   └── after.jpg
    └── kurasi-qa-auto-suite/
        ├── before.jpg
        └── after.jpg
```

Gunakan nama folder yang sama persis dengan slug skill aktual di repository. Daftar di atas adalah struktur yang diharapkan, tetapi tetap verifikasi file yang benar-benar ada.

Untuk setiap `before.jpg` dan `after.jpg`:

1. Buka dan periksa gambar secara visual.
2. Catat dimensinya dan apakah keduanya benar-benar menggambarkan objek/halaman yang dapat dibandingkan.
3. Cocokkan screenshot dengan skill yang sesuai.
4. Gunakan gambar `before.jpg` sebagai kondisi sebelum dan `after.jpg` sebagai kondisi sesudah.
5. Jangan menukar label, mengarang hasil, atau menambahkan klaim yang tidak didukung screenshot.
6. Jangan memotong, menimpa, memoles, atau memanipulasi isi screenshot sehingga perubahan terlihat lebih bagus daripada sumber aslinya.
7. Pertahankan gambar sumber. Jika perlu membuat thumbnail/optimized copy, simpan sebagai derived asset baru dan jangan menimpa file asli.
8. Tampilkan caption yang jujur. Sebutkan jenis perbaikan yang memang terlihat atau dapat dijelaskan dari cakupan skill.

Aturan jika aset tidak lengkap:

- Jika kedua file tersedia, tampilkan perbandingan before dan after.
- Jika hanya `before.jpg` tersedia, tampilkan sebagai contoh kondisi before dan tandai bahwa pasangan after belum disediakan. Jangan membuat after palsu.
- Jika hanya `after.jpg` tersedia, tampilkan sebagai contoh hasil after dan tandai bahwa pasangan before belum disediakan. Jangan membuat before palsu.
- Jika keduanya tidak tersedia, jangan membuat screenshot fiktif. Tetap tampilkan penjelasan skill dalam bentuk konten tekstual/diagram CSS sederhana yang tidak berpura-pura sebagai bukti before/after, atau sembunyikan visual comparison untuk skill tersebut dan catat aset yang belum tersedia.
- Jangan mengisi folder kosong dengan stock image, ilustrasi generik, atau hasil screenshot yang dibuat-buat.

### 3.3. Asset manifest wajib

Sebelum implementasi, buat asset manifest internal dalam catatan rencana atau laporan akhir.

| File | Hasil inspeksi | Instruksi | Penempatan | Status |
|---|---|---|---|---|
| `bg.mp4` | Isi, durasi, dimensi, rasio | Hero full-screen jika tersedia | Hero background | PLANNED / USED / BLOCKED / NOT FOUND |
| `bg.jpg` | Isi, dimensi, focal point | Poster/fallback atau hero image | Hero | PLANNED / USED / BLOCKED / NOT FOUND |
| `assets/before-after/kurasi/before.jpg` | Screenshot sebelum | Before Kurasi | Showcase Kurasi | PLANNED / USED / BLOCKED / NOT FOUND |
| `assets/before-after/kurasi/after.jpg` | Screenshot sesudah | After Kurasi | Showcase Kurasi | PLANNED / USED / BLOCKED / NOT FOUND |

Tambahkan satu baris untuk setiap file screenshot dan aset lain yang benar-benar ditemukan. Status harus mencerminkan keadaan aktual.

---

## 4. Tujuan pengalaman dan arah desain

### 4.1. Audiens utama

Rancang halaman untuk:

- Developer yang menggunakan AI coding agent.
- Frontend dan backend engineer.
- Product designer dan UI/UX designer.
- Maintainer proyek dan technical writer.
- QA engineer dan software tester.
- Pengguna yang ingin meningkatkan kualitas output AI dalam pekerjaan software.

Jangan membuat konten hanya untuk pembaca yang sudah memahami istilah internal Kurasi. Jelaskan istilah teknis secara singkat ketika pertama kali muncul.

### 4.2. Design direction

Gunakan `design.md` sebagai panduan umum, kemudian tentukan arah visual yang konsisten dengan identitas Kurasi.

Arah yang diharapkan:

- Editorial-technical, modern, matang, ekspresif, dan berkarakter.
- Terasa seperti website produk digital yang diart-direct secara khusus, bukan template SaaS atau skin komponen generik.
- Target visual untuk landing page Kurasi: `ENERGY 3 / RHYTHM 3 / MOTION 2`, kecuali aset, brand direction, atau kendala teknis aktual memberi alasan kuat untuk nilai lain.
- Afternya harus memiliki kualitas visual yang jelas lebih matang: komposisi yang lebih kuat, tipografi yang dirancang, media yang terintegrasi, surface/depth yang halus, serta motion yang terlihat dan terarah.
- Tipografi kuat dan mudah dibaca.
- Hierarki visual jelas.
- Komposisi dinamis tetapi terkendali.
- Banyak ruang untuk konten dan screenshot yang benar-benar penting.
- Warna digunakan sebagai sistem, bukan dekorasi acak.
- Elemen visual menonjol karena relevansi dan proporsi, bukan karena semua elemen diberi efek.

Jangan meniru Linear, Vercel, Stripe, Notion, atau produk lain secara langsung. Referensi umum boleh dipelajari, tetapi hasil harus mempunyai identitas sendiri.

Tetapkan design dials sebelum membangun:

- `ENERGY`: pilih 1, 2, atau 3 berdasarkan identitas produk.
- `RHYTHM`: pilih 1, 2, atau 3. Gunakan variasi komposisi sesuai isi, bukan memaksakan semua section sama atau membuat asimetri acak.
- `MOTION`: pilih 1, 2, atau 3. Motion harus punya tujuan dan mematuhi reduced motion.

Catat satu baris design read sebelum implementasi. Contoh format:

```text
Reading this as: developer-tool landing page for developers and product teams,
with a distinctive editorial-technical visual language, ENERGY 3 / RHYTHM 3 / MOTION 2. The page should feel crafted, contemporary, visually rich, and alive without becoming noisy.
```

### 4.3. Prinsip visual wajib

- Gunakan sistem warna dengan warna inti, neutral, dan semantic colors yang jelas.
- Pilih font dari font proyek atau font yang sudah disediakan. Jika harus memilih font baru, pilih berdasarkan keterbacaan, identitas, ketersediaan, dan lisensi.
- Gunakan skala typography yang konsisten.
- Gunakan spacing scale dan radius scale yang terbatas dan konsisten.
- Gunakan shadow untuk hierarki elevasi yang nyata, bukan pada semua komponen.
- Gunakan gradient, glow, glass, blur, pattern, dan decorative shapes hanya bila memiliki fungsi yang jelas.
- Gunakan ikon yang relevan dan konsisten. Hindari emoji sebagai ikon UI.
- Jangan membuat badge dekoratif bertuliskan `AI Powered`, `New`, `Beta`, `Premium`, `Trusted`, atau label serupa tanpa fakta dan fungsi nyata.
- Jangan membuat dot status dekoratif, separator `•`/`|` yang tidak diperlukan, garis berwarna, atau capsule label hanya untuk mengisi ruang.
- Jangan membuat setiap section menjadi judul di tengah lalu grid card yang sama.
- Jangan memaksakan bento grid, 3-column layout, atau card di dalam card.
- Jangan membuat layout simetris sempurna hanya demi keteraturan. Jangan pula membuat asimetri acak untuk terlihat kreatif. Gunakan komposisi sesuai bobot dan hubungan konten.
- Satu layar dapat memiliki focal point yang jelas; elemen pendukung harus memiliki visual weight yang lebih rendah.
- Pastikan desain tetap matang walaupun efek dekoratif dihilangkan.

---

### 4.4. Standar visual craft dan motion untuk hasil akhir

Hasil `after` tidak boleh berhenti pada desain yang sekadar rapi, responsif, dan bebas badge dekoratif. Landing page harus terasa seperti produk digital yang dirancang oleh tim desain yang matang.

**Larangan hasil generik:**

- Jangan membuat navbar bootstrap-like dengan logo di kiri, item tengah yang sekadar berjejer, dan satu tombol kanan tanpa detail visual atau perilaku yang dirancang.
- Jangan membuat hero hanya berupa satu kolom teks di atas video background gelap, lalu langsung beralih ke section dua kolom standar. Pola tersebut hanya boleh dipakai bila diperkuat oleh komposisi visual yang benar-benar relevan.
- Jangan menggunakan susunan berulang `section heading + paragraph + three equal cards` untuk sebagian besar halaman.
- Jangan menjadikan semua konten sebagai kartu putih dengan radius/shadow yang sama.
- Jangan mengandalkan warna aksen, badge, atau rounded corners sebagai satu-satunya pembeda antara `before` dan `after`.
- Jangan menggunakan animasi fade-up identik untuk semua section.

**Ekspektasi art direction:**

- Buat satu ide visual utama yang terinspirasi dari karakter Kurasi: editorial-technical, crafted, precise, dan expressive.
- Gunakan typography display yang kuat dan body text yang nyaman; atur line break, measure, scale, dan weight secara manual pada breakpoint penting.
- Integrasikan `bg.mp4` atau `bg.jpg` dengan foreground yang dikomposisikan, bukan sekadar menaruh teks di atas media. Pertimbangkan focal crop, mask, gradient/scrim yang bertahap, layered screenshot/diagram, visual fragments, atau elemen visual lain yang berasal dari aset dan konten valid.
- Gunakan komposisi section yang bervariasi: editorial split, full-bleed media, overlapping screenshot, horizontal comparison, timeline/flow, typographic section, gallery, code showcase, atau format lain jika sesuai konten.
- Buat detail desain konsisten: grid, page gutters, border language, shadow/depth, color transitions, icon scale, hover/focus states, dan component proportions.
- Gunakan motion choreographed: hero entrance, stagger yang tidak seragam, section reveal, image/media movement, hover/press feedback, active navigation, dan transitions yang memberi continuity. Pilih subset yang paling relevan.
- Pertahankan aksesibilitas dan reduced motion. Motion harus punya fallback yang tetap mempertahankan hirarki dan informasi.

**Visual refinement wajib dilakukan dua kali:**

1. Structural pass: pastikan informasi, layout, responsivitas, accessibility, dan fungsi bekerja.
2. Art-direction/polish pass: buka halaman di browser, evaluasi komposisi, typographic rhythm, media crop, depth, surface details, motion, hover, active states, dan konsistensi visual. Lakukan perbaikan berdasarkan hasil render, bukan hanya kode.

Sebelum menyelesaikan, bandingkan screenshot `after` dengan `before` pada viewport dan state setara. `After` harus menunjukkan peningkatan yang terlihat pada aspek yang memang ditangani Kurasi. Jangan klaim peningkatan jika hasilnya hanya berubah warna atau konten.

### 4.5. Standar anti-boxification dan desain custom yang tidak boleh dinegosiasikan

Hasil akhir tidak boleh sekadar mengganti warna, radius, border, shadow, atau bentuk badge dari template generik. Itu bukan redesign yang memadai.

Wajib melakukan kustomisasi visual yang nyata pada:

1. **Komposisi halaman:** buat urutan section dan focal point yang sesuai narasi Kurasi. Jangan mengulang judul tengah + grid card yang sama.
2. **Typography:** susun display type, heading, body, metadata, code, ukuran, weight, line-height, lebar teks, dan line break secara sengaja.
3. **Component anatomy:** atur ulang proporsi, density, alignment, hierarchy, dan variant komponen. Jangan hanya mengganti radius.
4. **Surface language:** kombinasikan open layout, direct surface, editorial blocks, media, divider, layer, dan card hanya ketika dibutuhkan. Jangan membungkus semua konten menjadi kotak.
5. **Badge/label discipline:** label yang tidak memiliki arti harus dihapus. Mengubah pill menjadi kotak, outlined tag, atau eyebrow tidak menyelesaikan masalah.
6. **Media treatment:** jadikan aset yang disediakan sebagai bagian dari art direction. Perhatikan crop, focal point, scale, overlay, dan hubungan media dengan teks.
7. **Motion system:** rancang feedback kontrol, entrance yang dipilih, transisi section, before/after interaction, dan state transition. Jangan menerapkan satu preset animasi ke seluruh elemen.
8. **Responsive composition:** rancang ulang hierarki dan relasi antar-elemen pada mobile. Jangan menumpuk semua kotak desktop menjadi kotak mobile identik.

Untuk landing page Kurasi yang panjang, gunakan beberapa grammar komposisi yang berbeda sesuai kebutuhan, seperti hero media-led, editorial introduction, comparison stage, workflow diagram, open skill catalogue, typography-led installation area, dan CTA. Ini contoh pilihan, bukan daftar section wajib. Hindari urutan template yang monoton.

**Penolakan wajib:** jika hasil masih terlihat seperti Bootstrap/Preline/Tailwind demo yang hanya diganti warna/radius, jika semua section menjadi kumpulan rectangle, atau jika badge dekoratif hanya diganti bentuk, lakukan redesign sebelum selesai.

Gunakan `skills/kurasi-ui/references/visual-craft-and-component-design.md` sebagai acuan detail bila tersedia.



## 5. Arsitektur halaman dan section yang harus dirancang


Bangun halaman sebagai satu narasi yang runtut. Section di bawah ini adalah kebutuhan konten, bukan perintah untuk menggunakan layout yang sama. Kamu boleh menggabungkan atau mengubah urutan apabila ada alasan UX yang jelas, tetapi jangan menghilangkan topik penting.

### 5.1. Skip link dan site header

Elemen:

- Skip-to-content link yang terlihat saat keyboard focus.
- Header/site navigation dengan logo atau wordmark.
- Navigasi utama menuju section yang benar-benar tersedia.
- Link GitHub repository yang telah diverifikasi.
- CTA install atau explore skills.
- Mobile menu button dengan accessible name, `aria-expanded`, dan `aria-controls`.
- Mobile navigation panel/drawer yang dapat dibuka dan ditutup dengan benar.

Aturan:

- Jika logo/wordmark resmi ditemukan, gunakan file tersebut dan pertahankan proporsi.
- Jika tidak ada logo, gunakan wordmark teks `Kurasi` dengan typography yang dirancang. Jangan membuat logo baru tanpa persetujuan.
- Jangan menambahkan nama aplikasi dua kali di samping logo yang sudah mengandung wordmark.
- Jangan menambahkan label `Official`, `AI Powered`, `Developer Tool`, atau badge lain tanpa kebutuhan nyata.
- Jangan mengulang judul halaman dalam header, breadcrumb, dan subtitle.
- Pada desktop, atur nav agar ringkas dan mudah dipindai.
- Pada mobile, jangan memaksakan semua item navigasi tetap berjejer.
- Jangan menggunakan link yang mengarah ke section yang tidak ada.

### 5.2. Hero section dengan media background

Hero merupakan bagian visual utama halaman.

Komponen dan elemen:

- Media background dari `bg.mp4` atau `bg.jpg` jika ditemukan, mengikuti Section 3.
- Overlay/scrim secukupnya jika diperlukan untuk keterbacaan.
- Navigation berada di area yang jelas dan kontras.
- Eyebrow text opsional, hanya jika menambah konteks baru.
- H1 yang langsung menjelaskan Kurasi.
- Supporting paragraph yang menjelaskan bahwa Kurasi adalah kumpulan agent skills modular.
- Primary CTA menuju bagian instalasi atau daftar skill.
- Secondary CTA menuju before/after showcase.
- Optional inline repository link.
- Video pause/resume control jika memakai video bergerak terus-menerus.

Arah pesan yang dapat dikembangkan, bukan copy final wajib:

- `Instruksi kerja yang membantu AI coding agent menghasilkan pekerjaan yang lebih terarah dan dapat diverifikasi.`
- Jelaskan bahwa Kurasi menyatukan standar untuk interface, responsive behavior, accessibility, product writing, documentation, code comments, dan QA.

Jangan:

- Menampilkan banyak CTA dengan prioritas yang sama.
- Menaruh kumpulan badge di atas H1.
- Menampilkan angka atau statistik yang tidak bersumber.
- Membuat headline hiperbolis seperti "Revolutionary AI Development".
- Menutupi background media dengan ornamen berlebihan.
- Membuat teks hero terlalu panjang sehingga menghalangi media.

### 5.3. Intro: apa itu Kurasi

Jelaskan dengan bahasa yang mudah dipahami:

- Kurasi adalah kumpulan instruksi modular untuk AI coding agent.
- Skill membantu agent memahami konteks proyek, memilih pendekatan, mengikuti standar, serta memverifikasi pekerjaan.
- Pengguna dapat memilih skill sesuai pekerjaan.
- Kurasi bukan framework atau aplikasi yang otomatis mengubah proyek.

Gunakan komposisi yang lebih editorial daripada sekadar tiga feature cards. Contoh: teks utama dengan daftar prinsip, visual dokumentasi/struktur skill yang nyata, atau diagram sederhana yang dibuat dari data repository.

### 5.4. Masalah yang disasar Kurasi

Tampilkan masalah yang realistis dan relevan, misalnya:

- UI terlihat ramai tetapi tidak memiliki hierarki yang jelas.
- Komponen dibuat tanpa kebutuhan atau perilaku yang benar.
- Responsive layout hanya diuji pada satu ukuran layar.
- Accessibility dianggap sebagai pekerjaan tambahan.
- Copy UI terdengar generik atau mengandung klaim yang tidak didukung.
- README tidak sesuai dengan implementasi.
- Komentar kode mengulang hal yang sudah terlihat dari kode.
- Pengujian hanya memeriksa endpoint utama dan melewatkan elemen UI.

Jelaskan bahwa Kurasi membantu mengurangi pola tersebut melalui instruksi dan proses kerja yang lebih terarah. Hindari menyatakan bahwa semua masalah akan otomatis hilang.

### 5.5. Sebelum dan sesudah menggunakan Kurasi

Buat section perbandingan yang jelas dan mudah dipindai.

Gunakan dua kelompok:

**Tanpa Kurasi (contoh pola risiko):**

- Agent mungkin memilih pola desain default tanpa memeriksa konteks produk.
- Agent mungkin menambahkan komponen dekoratif yang tidak diperlukan.
- Pemeriksaan responsive/accessibility bisa tidak lengkap jika tidak diminta.
- Dokumentasi atau komentar dapat menjadi generik jika tidak direview.
- Test dapat berfokus pada happy path dan melewatkan variasi penting.

**Dengan Kurasi (alur yang diarahkan):**

- Agent memeriksa project, requirement, aset, dan konvensi sebelum memilih solusi.
- Keputusan visual harus mempunyai tujuan dan konsisten.
- Responsive behavior dan accessibility dipertimbangkan sejak implementasi.
- Copy dan dokumentasi disesuaikan dengan fakta dan audiens.
- Testing dibuat traceable dan hasil dilaporkan berdasarkan bukti.

Tandai bagian ini sebagai perbandingan pendekatan kerja, bukan jaminan bahwa semua agent tanpa Kurasi pasti buruk atau semua hasil dengan Kurasi pasti sempurna.

Gunakan tabel, dua kolom naratif, atau komposisi yang paling mudah dibandingkan. Hindari mengisi kedua sisi dengan daftar generik yang sama panjang jika tidak menambah kejelasan.

### 5.6. Showcase before/after per skill

Buat satu section showcase yang menampilkan sembilan skill secara individual sesuai aset yang tersedia:

1. Kurasi Core: `assets/before-after/kurasi/`
2. Kurasi UI: `assets/before-after/kurasi-ui/`
3. Kurasi Layout Mobile: `assets/before-after/kurasi-layoutmobile/`
4. Kurasi Human: `assets/before-after/kurasi-human/`
5. Kurasi Copywriting: `assets/before-after/kurasi-copywriting/`
6. Kurasi Docs Writer: `assets/before-after/kurasi-docs-writer/`
7. Kurasi Code Comments: `assets/before-after/kurasi-code-comments/`
8. Kurasi QA Auto Suite: `assets/before-after/kurasi-qa-auto-suite/`
9. Kurasi Laravel: `assets/before-after/kurasi-laravel/` (opsional; screenshot hanya jika ada UI Laravel yang benar-benar dibandingkan. Bukti kode dan test tetap wajib menjadi evidence utama).

Untuk setiap showcase:

- Nama skill dan deskripsi satu paragraf yang spesifik.
- Tampilkan `before.jpg` dan `after.jpg` jika keduanya tersedia.
- Label `Before` dan `After` harus terlihat dan tidak hanya dibedakan dengan warna.
- Gunakan `<figure>` dan `<figcaption>` atau struktur semantik setara.
- Alt text harus mendeskripsikan isi screenshot, bukan sekadar "before image" atau "after image".
- Jangan memaksakan semua kartu memiliki tinggi atau struktur internal yang sama apabila kontennya berbeda. Tetap jaga sistem spacing dan typography.
- Gunakan gambar secara utuh. Hindari cropping screenshot antarmuka yang memotong detail penting.
- Pada desktop, side-by-side dapat digunakan bila lebar cukup. Pada mobile, susun before dan after secara vertikal atau gunakan kontrol perbandingan yang aksesibel.
- Jika membuat image comparison slider, wajib menyediakan kontrol keyboard, label aksesibel, nilai awal, nilai minimum/maksimum, dan alternatif side-by-side. Jangan membuat slider dekoratif yang tidak berfungsi.
- Jangan membuat klaim hasil lebih baik daripada yang benar-benar terlihat pada screenshot.
- Sertakan tautan untuk melihat gambar lebih besar hanya jika interaksi lightbox/viewer benar-benar berfungsi dan aksesibel.

Untuk setiap skill, jelaskan dampak yang relevan:

| Skill | Jenis perubahan yang layak dijelaskan |
|---|---|
| Kurasi Core | Keputusan lebih terarah, alasan desain tertulis, dan pemeriksaan sebelum delivery. |
| Kurasi UI | Hierarki visual, konsistensi komponen, branding, spacing, dan pengurangan elemen dekoratif. |
| Kurasi Layout Mobile | Reflow, navigasi, ukuran target sentuh, overflow, dan pengalaman antar viewport. |
| Kurasi Human | Contrast, focus, keyboard, semantics, form feedback, dan aksesibilitas. |
| Kurasi Copywriting | Kejelasan headline, label, CTA, pesan, dan penghilangan klaim/teks generik. |
| Kurasi Docs Writer | Struktur, kejelasan, akurasi teknis, contoh, dan konsistensi dokumentasi. |
| Kurasi Code Comments | Komentar yang menjelaskan alasan/kontrak, docblock yang tepat, dan penghapusan komentar yang tidak memberi informasi. |
| Kurasi QA Auto Suite | Inventaris halaman/elemen, testability, traceability, bukti interaksi, dan laporan defect. |
| Kurasi Laravel | Struktur Laravel, batas tanggung jawab, validasi, otorisasi, data integrity, keamanan, test, dan kemudahan maintenance. |

Deskripsi tersebut harus sesuai dengan screenshot dan kemampuan skill aktual. Jangan mengklaim visual after sebagai hasil Kurasi jika sumber screenshot tidak menjelaskan hubungan tersebut. Jika sumber aset memang disediakan sebagai before/after oleh pengguna, gunakan penamaan itu sesuai instruksi pengguna.
Untuk `kurasi-laravel`, jangan memaksakan screenshot before/after sebagai bukti utama. Tampilkan code diff terpilih, peta struktur yang ringkas, contoh keputusan arsitektur, dan ringkasan test yang benar-benar dijalankan. Screenshot hanya menjadi bukti tambahan ketika halaman Laravel yang nyata ikut diuji.

### 5.7. Showcase sembilan skill

Selain before/after, sediakan bagian katalog skill yang menjelaskan:

- Nama skill.
- Tujuan utama.
- Kapan digunakan.
- Cakupan pekerjaan.
- Contoh jenis tugas.
- Command instalasi selektif.

Gunakan visual yang membantu perbedaan antar-skill terlihat. Jangan sekadar mengulang paragraf yang sama dengan mengganti nama skill.

Tampilan katalog boleh menggunakan list, grid yang teratur, atau layout editorial. Pastikan sembilan skill mudah ditemukan dan tidak dibuat menjadi sembilan card yang identik bila ada cara yang lebih informatif.

### 5.8. Alur kerja Kurasi

Jelaskan cara penggunaan secara konseptual, misalnya:

1. Pilih pekerjaan yang ingin dilakukan.
2. Pasang atau aktifkan skill yang relevan.
3. Berikan konteks proyek dan requirement yang benar.
4. Agent memeriksa repository serta aturan skill.
5. Agent melaksanakan pekerjaan dan melakukan verifikasi sesuai cakupan.
6. Pengguna meninjau hasil dan bukti.

Sesuaikan urutan dengan dokumentasi aktual. Jangan menyiratkan bahwa instalasi skill otomatis menjalankan seluruh alur tersebut tanpa prompt atau permintaan pengguna.

Visual alur dapat berupa timeline, diagram proses, atau editorial steps. Jumlah langkah mengikuti proses yang sebenarnya, bukan dipaksakan menjadi tiga.

### 5.9. Installation section

Bagian instalasi harus sangat mudah digunakan.

Periksa command aktual pada README. Untuk repository `mdodeep/kurasi`, command yang diharapkan adalah:

**Lihat skill yang tersedia:**

```bash
npx skills add mdodeep/kurasi --list
```

**Install seluruh skill:**

```bash
npx skills add mdodeep/kurasi --all
```

**Install skill tertentu:**

```bash
npx skills add mdodeep/kurasi \
  --skill kurasi \
  --skill kurasi-ui \
  --skill kurasi-layoutmobile
```

Tambahkan contoh selektif untuk Docs Writer, Code Comments, Human, Copywriting, dan QA Auto Suite berdasarkan nama skill aktual.

Elemen UI:

- Code block dengan font monospace yang mudah dibaca.
- Tombol copy pada masing-masing command block.
- Feedback setelah copy, misalnya `Copied` atau pesan kegagalan.
- Link ke repository.
- Keterangan bahwa pengguna perlu Node.js/npm untuk menjalankan `npx`, sesuai dokumentasi CLI.
- Link ke dokumentasi resmi Skills CLI apabila sesuai.

Pastikan tombol copy benar-benar bekerja. Jangan menampilkan tombol yang hanya dekoratif.

Jangan mengklaim command berhasil diuji apabila belum dijalankan pada environment yang mendukungnya. Jangan mengasumsikan semua coding agent memiliki cara aktivasi yang sama; arahkan pengguna memeriksa dukungan CLI saat ini.

### 5.10. Resource dan tools pendukung

Tampilkan resource yang benar-benar ada pada repository, misalnya:

- `README.md`.
- `design.md`.
- `test-prompt.md`.
- `scenario-test.md`.
- QA templates.
- Human contrast checker.
- `CONTRIBUTING.md`.

Jangan menampilkan resource yang tidak ditemukan saat inspeksi.

Deskripsikan secara singkat fungsi tiap resource. Tautkan ke file atau repository path yang valid, bukan URL yang ditebak.

### 5.11. FAQ

Buat FAQ berdasarkan pertanyaan nyata yang relevan terhadap Kurasi. Pertanyaan yang dapat dipertimbangkan:

- Apa itu Kurasi?
- Apakah Kurasi merupakan framework atau UI component library?
- Apakah saya harus memasang seluruh skill?
- Bagaimana cara memasang satu skill saja?
- Apakah Kurasi hanya untuk frontend?
- Apakah Kurasi menggantikan test runner atau QA engineer?
- Apakah Kurasi menjamin aplikasi bebas bug?
- Apakah Kurasi menetapkan satu framework atau gaya desain?
- Bagaimana cara memperbarui skill?

Jawab berdasarkan README dan implementasi aktual. Jangan menambahkan pertanyaan template tentang refund, subscription, uptime, atau keamanan layanan apabila konteksnya tidak relevan.

Gunakan accordion hanya jika memberikan manfaat navigasi. Pastikan keyboard interaction dan `aria-expanded`/`aria-controls` benar.

### 5.12. Final CTA

Buat penutup yang mengajak pengguna memeriksa skill dan memasang yang relevan.

Komponen:

- Heading yang jelas.
- Penjelasan singkat.
- Primary CTA ke bagian instalasi atau command.
- Secondary CTA ke repository GitHub.

Jangan membuat urgensi palsu, klaim adopsi, atau janji hasil.

### 5.13. Footer

Cantumkan informasi seperlunya:

- Wordmark/nama Kurasi.
- Ringkasan satu kalimat.
- Link GitHub repository.
- Link dokumentasi/README.
- Link instalasi.
- License jika terverifikasi.
- Author/maintainer `mdodeep`.
- Copyright hanya jika sesuai dengan file LICENSE dan metadata repository.

Jangan membuat footer empat kolom template jika link yang tersedia tidak membutuhkan struktur tersebut. Jangan menambahkan social media palsu.

---

## 6. Komponen dan elemen UI yang harus dipertimbangkan secara eksplisit

Buat component inventory sebelum implementasi. Daftar ini menjelaskan komponen yang relevan untuk landing page; bukan kewajiban memasukkan seluruhnya. Pilih yang mendukung konten dan interaksi aktual.

### 6.1. Struktur dan navigasi

- `AppShell` atau root page layout.
- Skip link.
- `SiteHeader`.
- Brand/logo/wordmark.
- `PrimaryNavigation`.
- Navigation link/anchor.
- GitHub external link.
- Mobile menu toggle.
- Mobile navigation panel.
- `MainContent`.
- Section wrapper/container.
- Breadcrumb hanya jika struktur navigasi benar-benar membutuhkannya.
- `SiteFooter`.

### 6.2. Hero dan media

- Hero section.
- Video background atau image background sesuai aset.
- Video poster/fallback.
- Contrast overlay/scrim jika diperlukan.
- Hero content wrapper.
- Eyebrow text opsional.
- H1.
- Supporting paragraph.
- Primary CTA.
- Secondary CTA.
- Media pause/resume button bila menggunakan video loop.

### 6.3. Konten dan struktur informasi

- Section heading.
- Section introduction.
- Paragraph.
- Feature list.
- Comparison table atau comparison panels.
- Process/timeline/flow component.
- Skill overview list/grid.
- Skill detail panel/card.
- Resource link list.
- FAQ accordion.
- Final CTA section.

### 6.4. Before/after components

- Before/after showcase section.
- Skill showcase item.
- Comparison wrapper.
- Before figure.
- After figure.
- Visible text labels.
- Image viewport.
- Caption.
- Optional image zoom/lightbox, hanya jika ada kebutuhan dan implementasi nyata.
- Optional comparison slider dengan keyboard support, hanya jika memang lebih berguna daripada side-by-side.
- Missing asset state yang jujur.

### 6.5. Action dan feedback

- Primary button.
- Secondary button.
- Text link.
- Copy command button.
- Copy success/failure feedback.
- External link indicator bila relevan.
- Video pause/resume control.
- Accordion trigger.
- Mobile menu trigger.
- Back-to-top link hanya jika halaman panjang dan kontrol tersebut membantu.

### 6.6. Typography dan visual primitives

- H1, H2, H3 sesuai hierarki.
- Body text.
- Caption.
- Code/inline code.
- Code block.
- Inline link.
- Divider hanya untuk memisahkan kelompok konten yang benar-benar berbeda.
- Icon yang relevan.
- List dan ordered steps.
- Figure dan figcaption.

### 6.7. States

Rancang state yang relevan:

- Default.
- Hover.
- Focus-visible.
- Active/pressed.
- Disabled jika ada kondisi disabled.
- Loading jika ada operasi async.
- Success/error feedback untuk copy command.
- Expanded/collapsed untuk navigation dan FAQ.
- Video playing/paused jika video digunakan.
- Fallback/error ketika media gagal dimuat.
- Empty/unavailable asset state apabila screenshot before/after tidak tersedia.

Jangan membuat badge status palsu atau angka notification yang tidak ada.

### 6.8. Elemen dekoratif yang harus dikendalikan

Hindari elemen berikut kecuali ada fungsi visual yang dapat dijelaskan:

- Badge dekoratif.
- Status dot tanpa status nyata.
- Separator `•` atau `|` yang tidak dibutuhkan.
- Glow berlebihan.
- Gradient pada setiap card.
- Floating blob.
- Decorative grid/dot background.
- Random circles dan geometric shapes.
- Icon dalam lingkaran pada setiap card tanpa alasan.
- Arrow pada setiap button.
- Repeated card-in-card.
- Ornamen yang bersaing dengan screenshot.

---

## 7. Interaksi yang benar-benar harus berfungsi

Semua kontrol yang terlihat harus menjalankan perilaku yang dijanjikan.

### Header dan navigation

- Link anchor menuju section yang benar.
- Mobile menu dapat dibuka dan ditutup.
- `aria-expanded` berubah sesuai state.
- Escape menutup menu jika pola komponen membutuhkannya.
- Setelah memilih menu di mobile, navigasi dan fokus tetap masuk akal.
- Tidak ada nav item yang mengarah ke ID yang tidak ada.

### Copy command

- Copy button menyalin command yang tepat, bukan teks lain di sekitar block.
- Tampilkan feedback yang dapat dipersepsi.
- Tangani kegagalan clipboard API dengan fallback yang aman jika memungkinkan.
- Jangan menampilkan status sukses sebelum operasi copy berhasil.

### Before/after gallery

- Jika hanya side-by-side, gambar dapat dibuka/ditampilkan tanpa kontrol palsu.
- Jika ada slider, kontrol harus berfungsi dengan pointer, keyboard, dan assistive technology.
- Jangan mengharuskan drag sebagai satu-satunya cara membandingkan gambar.
- Jika menggunakan tab/filter per skill, seluruh tab harus benar-benar berfungsi dan state-nya diumumkan secara aksesibel.

### FAQ

- Accordion membuka dan menutup panel yang benar.
- Trigger berupa button native.
- `aria-expanded` dan `aria-controls` akurat.
- Keyboard behavior sesuai pola komponen.

### Video

- Pause/resume bekerja.
- Status button mencerminkan state aktual.
- Reduced motion menampilkan perlakuan statis yang sesuai.
- Kegagalan video memiliki fallback.

Jangan memasang interaksi hanya untuk membuat halaman terlihat interaktif. Jika elemen tidak mempunyai fungsi, jangan tampilkan sebagai kontrol.

---

## 8. Responsive design requirements

Landing page harus dirancang untuk beragam lebar viewport, bukan hanya satu ukuran desktop dan satu ukuran ponsel.

Periksa sekurang-kurangnya:

- Small mobile sekitar 320–360 CSS px.
- Common mobile sekitar 375–430 CSS px.
- Large mobile.
- Tablet portrait dan landscape.
- Small laptop.
- Desktop standar.
- Wide desktop.
- Lebar di sekitar setiap breakpoint.

Angka di atas adalah ukuran uji contoh, bukan breakpoint wajib. Tentukan breakpoint ketika komposisi konten benar-benar mulai tidak bekerja.

### Perilaku responsif yang diharapkan

- Header beralih ke pola navigasi mobile tanpa overflow.
- Hero menyesuaikan tinggi, crop video/image, focal point, dan posisi teks.
- H1 tidak memenuhi seluruh layar atau terpotong.
- CTA dapat ditap dan tidak saling bertumpuk.
- Skill showcase menyesuaikan jumlah kolom berdasarkan lebar konten.
- Before/after berubah menjadi urutan yang mudah dibandingkan pada mobile.
- Screenshot tidak dicrop sehingga detail penting hilang.
- Code block dapat dibaca dan disalin tanpa membuat seluruh halaman overflow horizontal.
- FAQ tetap mudah dioperasikan.
- Footer tidak menjadi kolom sempit yang sulit dibaca.
- Sticky/fixed elements tidak menutup konten.
- Safe-area inset dihormati bila ada elemen fixed.

Jangan menyembunyikan overflow dengan `overflow-x: hidden` sebagai pengganti memperbaiki sumber masalah. Scroll horizontal lokal boleh digunakan untuk konten yang memang memerlukannya, misalnya code block, dengan kontrol yang jelas.

---

## 9. Accessibility dan human-centered requirements

Gunakan `kurasi-human` sebagai standar spesialis.

Minimal:

- Semantic HTML: `header`, `nav`, `main`, `section`, `footer`, heading hierarchy, `figure`, dan `button` sesuai perannya.
- Satu H1 utama yang deskriptif.
- Skip link.
- Semua gambar informatif memiliki alt text yang akurat.
- Media dekoratif tidak menghasilkan pengumuman screen reader yang berulang.
- Semua form/control memiliki accessible name.
- Icon-only button memiliki `aria-label` atau label tersembunyi.
- Fokus keyboard terlihat.
- Tab order logis.
- Kontras teks dan elemen UI diverifikasi, bukan ditebak.
- Informasi tidak hanya dibedakan melalui warna.
- Touch target mengikuti WCAG 2.2 AA dan sedapat mungkin mencapai ukuran yang lebih nyaman untuk penggunaan sentuh.
- `prefers-reduced-motion` dihormati.
- Autoplaying/looping video memiliki perlakuan aksesibel dan kontrol pause yang tepat.
- Accordion dan mobile navigation memiliki state ARIA yang akurat.
- Teks dapat diperbesar sampai 200% tanpa kehilangan konten/fungsi.
- Layout reflow pada lebar kecil.

Jangan menyatakan WCAG conformance hanya berdasarkan pemeriksaan otomatis atau contrast checker. Catat cakupan pemeriksaan manual yang benar-benar dilakukan.

---

## 10. Content design dan copywriting requirements

Gunakan `kurasi-copywriting`.

### Bahasa

- Gunakan Bahasa Indonesia sebagai bahasa utama landing page, kecuali repository atau instruksi pengguna menetapkan bahasa lain.
- Istilah teknis yang lazim seperti `AI coding agent`, `responsive`, `accessibility`, `test coverage`, dan `workflow` boleh dipertahankan bila lebih jelas.
- Gunakan istilah yang sama untuk konsep yang sama pada semua section.
- Hindari campuran bahasa tanpa alasan.

### Gaya tulisan

- Jelas, langsung, informatif, dan profesional.
- Hindari hype dan buzzword.
- Jelaskan manfaat secara spesifik.
- Jangan mengulang nama Kurasi di setiap kalimat.
- Hindari subtitle dekoratif yang mengulang H1.
- Hindari paragraf sangat panjang.
- Gunakan bullet hanya ketika membantu scanning.
- CTA menyebut tindakan yang akan dilakukan.

### Istilah/klaim yang harus dihindari tanpa bukti

Jangan memakai klaim seperti:

- `Revolutionary`.
- `Next-generation`.
- `Seamless`.
- `World-class`.
- `Industry-leading`.
- `Bug-free`.
- `100% secure`.
- `Guaranteed perfect UI`.
- `Boost productivity by X%`.

Jangan menulis seolah Kurasi adalah AI itu sendiri. Kurasi adalah instruksi yang dipakai AI coding agent.

---

## 11. Visual quality dan anti-slop review

Sebelum menyelesaikan halaman, lakukan audit visual terhadap semua section.

### Periksa hierarki dan komposisi

- Apakah setiap layar mempunyai focal point yang jelas?
- Apakah hubungan antara hero, konten, showcase, dan CTA mudah dipahami?
- Apakah section order mengikuti alur informasi?
- Apakah layout dibuat berdasarkan kebutuhan konten, bukan template?
- Apakah ada section yang hanya mengulang informasi sebelumnya?
- Apakah ada komponen yang terlalu dominan tanpa alasan?
- Apakah screenshot before/after mendapatkan ruang yang cukup?
- Apakah halaman terasa konsisten tanpa menjadi monoton?
- Apakah desain masih berupa template yang hanya diganti warna, radius, shadow, atau bentuk badge?
- Apakah hampir semua konten dibungkus kotak/card dengan anatomy dan proporsi yang sama?
- Apakah label dekoratif dihapus, bukan sekadar diubah dari pill menjadi kotak?
- Apakah composition, typography, component anatomy, surface language, media, motion, dan responsive behavior benar-benar dikustomisasi?
- Apakah ada bukti browser screenshot setelah visual refinement pass, bukan hanya screenshot awal?
- Apakah variasi komposisi terarah, bukan simetri kaku atau asimetri acak?

### Periksa branding dan elemen berulang

- Tidak ada logo dan nama produk yang diduplikasi.
- Tidak ada page title yang diulang di beberapa tempat tanpa fungsi.
- Tidak ada badge dekoratif.
- Tidak ada label yang tidak menambah informasi.
- Tidak ada separator bullet atau vertical bar yang ditempatkan sembarangan.
- Tidak ada status dot palsu.
- Tidak ada icon yang hanya menjadi ornamen.
- Tidak ada tombol dengan label generik.

### Periksa warna dan styling

- Palette konsisten dan sesuai arah visual.
- Accent digunakan secara terkendali.
- Kontras memenuhi kriteria.
- Shadow, border, radius, gradient, blur, dan glow digunakan sesuai tujuan.
- Typography memiliki scale yang jelas.
- Spacing konsisten tetapi memiliki ritme yang sesuai hierarki.
- Tidak semua section menggunakan latar atau card yang sama.

### Periksa before/after

- Screenshot benar-benar berasal dari aset yang disediakan.
- Before tidak tertukar dengan after.
- Tidak ada screenshot yang direkayasa.
- Ukuran tampilan cukup untuk membandingkan detail.
- Caption tidak mengarang perubahan.
- Jika gambar berbeda viewport, perbedaan tersebut dijelaskan, bukan disamarkan.

---

## 12. Technical implementation requirements

1. Periksa stack, framework, dependency, routing, build command, dan struktur proyek sebelum memilih implementasi.
2. Pertahankan stack yang sudah ada. Jangan membuat proyek frontend kedua jika aplikasi web sudah tersedia.
3. Jika repository hanya berisi skills dan tidak mempunyai aplikasi frontend, buat seluruh halaman eksperimen di dalam `kategori/` sesuai struktur pada Section 2.1. Jangan membuat folder output website lain di root dan jangan memindahkan atau mengubah isi skill sumber.
4. Reuse komponen, styles, icons, dan dependency yang sudah tersedia bila sesuai.
5. Jangan memasang dependency hanya untuk dekorasi atau menggandakan kemampuan library yang sudah ada.
6. Gunakan semantic HTML dan progressive enhancement.
7. Hindari inline styles berlebihan, CSS duplikat, selector yang terlalu kompleks, dan script yang menambal file source secara eksternal.
8. Pisahkan komponen berdasarkan tanggung jawab; jangan membuat satu komponen raksasa untuk seluruh landing page.
9. Jangan mengabstraksi setiap elemen sederhana menjadi komponen terpisah tanpa manfaat.
10. Berikan intrinsic dimensions atau `aspect-ratio` pada media dan reserve space untuk mencegah layout shift.
11. Hero media yang penting jangan dimuat dengan pola lazy yang menunda visual utama tanpa alasan. Optimalkan loading sesuai jenis aset.
12. Lazy-load screenshot yang berada jauh di bawah fold.
13. Gunakan format media dan ukuran file yang masuk akal. Jangan merusak sumber aset asli.
14. Hindari third-party script yang tidak diperlukan dan render-blocking script.
15. Pastikan external links valid dan tidak mengarah ke URL yang ditebak.
16. Pastikan document title, description, canonical jika relevan, Open Graph metadata, favicon jika tersedia, dan theme color sesuai isi halaman.
17. Jangan membuat favicon atau logo brand final baru tanpa aset atau persetujuan. Gunakan fallback teks/metadata yang jujur bila belum ada.
18. Jangan mengekspos environment variables, secrets, token, atau informasi internal.

---

## 13. QA dan verification untuk setiap varian

Lakukan verifikasi pada setiap folder `before/` dan `after/` secara terpisah. Jangan hanya menguji satu varian lalu menganggap pasangannya juga valid.

Pada eksperimen `before`, jangan memuat `kurasi-qa-auto-suite` sebagai skill yang sedang diuji. Pada eksperimen `after` kategori `kurasi-qa-auto-suite`, muat Core + QA Auto Suite. Untuk kategori lainnya, jalankan pemeriksaan netral yang sama sesuai kemampuan toolchain tanpa mengaktifkan skill spesialis lain. Catat dengan jelas perbedaan antara pemeriksaan netral dan pemeriksaan yang dihasilkan oleh skill target.

### 13.1. Inventaris dan verifikasi elemen

Buat inventaris ringkas untuk setiap varian yang dibangun. ID elemen harus unik di dalam eksperimen dan dapat ditelusuri ke folder serta file varian, misalnya `KUI-BEFORE-EL-001` dan `KUI-AFTER-EL-001`. Gunakan skema ID yang konsisten dan catat pemetaan elemen yang setara pada pasangan before/after. Catat setiap instance kontrol dan komponen penting, setidaknya:

- Header dan tiap navigation item.
- Mobile menu.
- Semua CTA/button.
- Setiap copy command button.
- Before/after figures dan setiap media.
- Setiap FAQ trigger.
- Video playback control bila digunakan.
- External links.
- Footer links.

Jangan menyatakan satu komponen berfungsi hanya karena satu instance sejenis berfungsi. Uji instance yang mempunyai handler, state, target, atau data berbeda.

### 13.2. Verifikasi kesetaraan eksperimen

Sebelum menyimpulkan dampak skill, pastikan pasangan `before` dan `after` menggunakan:

- Brief dan konten produk yang sama.
- Aset dan manifest media yang sama.
- `design.md` yang sama atau kondisi sama-sama tanpa `design.md`.
- Versi runtime, dependency, dan browser yang sebanding.
- Viewport screenshot yang sama.
- Fitur, section, data, dan interaksi yang diminta sama.
- Kondisi awal repository yang sama.

Catat setiap perbedaan yang tidak dapat dihindari. Jangan menyatakan bahwa skill menyebabkan perbedaan tertentu jika ada variabel lain yang berubah dan dapat memengaruhi hasil.

### 13.3. Functional tests

Uji satu per satu:

- Semua anchor navigation menuju section yang ada.
- GitHub links menuju repository yang benar.
- Mobile navigation membuka, menutup, dan menavigasi.
- Setiap copy button menyalin command yang sesuai.
- Copy feedback benar.
- FAQ setiap item dapat dibuka dan ditutup.
- Video pause/resume berfungsi jika tersedia.
- Media fallback berfungsi ketika media gagal dimuat.
- Lightbox/slider/tabs jika memang dibuat.
- Semua tombol dan link mempunyai tindakan yang benar.

### 13.4. Visual tests

Ambil screenshot pada beberapa viewport dan periksa:

- Hero media dan focal point.
- Header alignment dan spacing.
- Heading wrapping.
- CTA dimensions dan alignment.
- Skill catalog composition.
- Before/after comparison readability.
- Responsive section flow.
- Footer.
- Tidak ada clipping, overlap, broken images, atau layout shift yang jelas.

Gunakan screenshot comparison atau visual regression tool jika tersedia. Jangan menyebut pemeriksaan visual otomatis sebagai pengganti review manusia.

### 13.5. Responsive tests

Uji semua breakpoint utama dan lebar di sekitarnya. Pastikan tidak ada overflow horizontal yang tidak diinginkan, konten tertutup, elemen terlalu kecil, atau media crop yang keliru.

### 13.6. Accessibility tests

Periksa keyboard-only flow, focus order, visible focus, semantics, accessible name, alt text, contrast, reduced motion, zoom, dan state announcements yang relevan.

### 13.7. Build dan runtime

- Jalankan build command yang aktual.
- Jalankan lint/typecheck/test yang tersedia dan relevan.
- Jalankan aplikasi.
- Buka halaman yang dibangun melalui browser jika browser testing tersedia.
- Periksa console error dan network failures.
- Periksa semua media berhasil dimuat.
- Periksa link lokal dan anchor.

Jangan mengarang hasil eksekusi, screenshot, test count, coverage, atau skor performa. Jika suatu pemeriksaan tidak dapat dilakukan, tandai `NOT RUN` atau `BLOCKED` dan jelaskan alasannya.

---

## 14. Deliverables

Hasil wajib disimpan di dalam folder `kategori/`. Jangan hanya memberikan satu landing page di root.

### 14.1. Deliverables repository-level

1. `kategori/index.html`: hub yang menampilkan seluruh kategori dan akses ke pasangan before/after.
2. `kategori/README.md`: petunjuk menjalankan preview, membuka perbandingan, membaca manifest, dan memahami metode eksperimen.
3. `kategori/experiment-manifest.json`: daftar eksperimen, skill yang dimuat pada setiap kondisi, status run, dan link artefak.
4. `kategori/shared/asset-manifest.json`: daftar aset bersama beserta status penggunaan.
5. `kategori/shared/experiment-config.json`: brief bersama, `design.md` status/hash jika tersedia, viewport uji, toolchain, dan variabel bersama.

### 14.2. Deliverables per kategori skill

Untuk setiap kategori, sediakan:

1. `before/`: implementasi landing page baseline yang dapat dijalankan.
2. `after/`: implementasi landing page setelah skill sesuai matriks diaktifkan.
3. `comparison.html`: tampilan perbandingan before/after, termasuk tautan untuk membuka masing-masing varian secara penuh.
4. `report.md`: ringkasan metode, perubahan, evidence, hasil, perbedaan, limitation, dan confounding factors.
5. Dalam masing-masing varian: source/entry page, file style/script yang diperlukan, aset yang dipakai, `evidence/`, dan `run-manifest.json`.

### 14.3. Evidence wajib per varian

Ambil screenshot hasil aktual sekurang-kurangnya pada viewport berikut, jika tool browser tersedia:

- Desktop: 1440 × 900 CSS px.
- Laptop: 1280 × 800 CSS px.
- Tablet: 768 × 1024 CSS px.
- Mobile: 390 × 844 CSS px.
- Narrow mobile: 320 × 720 CSS px untuk memeriksa reflow dan overflow.

Simpan screenshot dengan nama yang jelas, misalnya `evidence/desktop-1440x900.png`. Jangan membuat screenshot pengganti secara manual atau memanipulasi bukti. Jika browser automation tidak tersedia, tandai screenshot sebagai `NOT RUN` dan jelaskan cara preview manual.

Setiap `run-manifest.json` minimal mencatat:

- Experiment/category slug.
- Variant: `before` atau `after`.
- Skills loaded (daftar slug aktual; `[]` jika tidak ada).
- Skill target yang sedang diuji.
- Apakah `design.md` digunakan.
- Prompt/brief identifier atau checksum jika memungkinkan.
- Asset manifest identifier.
- Git commit atau source snapshot.
- Agent/model/version jika diketahui.
- Runtime, browser, dan tool versions jika diketahui.
- Waktu run dalam format ISO 8601 jika tersedia.
- Build/test commands dan hasil aktual.
- Known limitations dan confounding factors.

Jangan menyimpan API key, token, kredensial, data pribadi, atau environment secrets ke manifest maupun screenshot.

### 14.4. Perbandingan dan laporan lintas kategori

`kategori/index.html` harus menyediakan navigasi ke setiap `comparison.html`. Tampilkan status kelengkapan, bukan angka kualitas fiktif. Pengunjung harus dapat melihat kategori, kondisi before, kondisi after, dan bukti terkait.

Buat ringkasan lintas eksperimen pada `kategori/README.md` atau file `kategori/summary.md` yang menjawab:

- Kategori mana yang berhasil dibangun lengkap?
- Kategori mana yang `BLOCKED` atau belum lengkap?
- Perbedaan visual apa yang benar-benar terlihat?
- Perbedaan fungsional atau teknis apa yang dibuktikan?
- Skill mana yang menghasilkan perubahan pada artifact non-visual?
- Apakah ada variabel yang mengganggu perbandingan?
- Apa yang tidak dapat disimpulkan dari eksperimen ini?

### 14.5. Ringkasan laporan akhir kepada pengguna

Sertakan pula:

1. Files changed di luar folder `kategori/`, jika ada.
2. Design direction bersama dan alasan singkat.
3. Daftar semua kategori dan kondisi skill before/after.
4. Component inventory yang relevan.
5. Asset manifest dan status media.
6. Screenshot evidence yang berhasil dibuat.
7. Functional, responsive, accessibility, dan build verification.
8. Perbedaan antar-varian yang didukung bukti.
9. Known limitations dan kategori yang belum selesai.

Jangan menulis `all tests passed`, `fully accessible`, `100% responsive`, atau klaim serupa apabila bukti aktual tidak mendukungnya.

---

## 15. Acceptance criteria

Paket eksperimen dapat dinyatakan selesai hanya jika seluruh kriteria berikut telah diperiksa. Setiap kategori yang terblokir harus tetap tercatat dan tidak boleh disembunyikan dari indeks.

### 15.1. Struktur dan batch experiment

- [ ] Semua output berada di root folder `kategori/`.
- [ ] `kategori/index.html`, `kategori/README.md`, dan `kategori/experiment-manifest.json` tersedia.
- [ ] Setiap skill yang benar-benar tersedia mempunyai folder kategori dengan `before/`, `after/`, `comparison.html`, dan `report.md`.
- [ ] `kurasi` membandingkan tanpa skill dengan Core.
- [ ] Setiap kategori spesialis membandingkan Core-only dengan Core + spesialis target.
- [ ] `kurasi-all` membandingkan tanpa skill dengan seluruh skill yang tersedia, jika seluruh kategori paket diuji.
- [ ] Tidak ada skill spesialis lain yang ikut termuat pada pasangan eksperimen satu skill.
- [ ] Baseline dan kondisi input dapat ditelusuri melalui manifest.
- [ ] Varian tidak saling menimpa atau menggunakan output kategori lain sebagai starting point.
- [ ] Setiap direktori before/after berisi halaman yang dapat dijalankan, bukan hanya screenshot.
- [ ] Perbedaan kondisi sebelum dan sesudah dijelaskan secara eksplisit.
- [ ] Skill non-visual dievaluasi menggunakan artifact yang sesuai, bukan dipaksa menghasilkan perbedaan visual palsu.
- [ ] Variabel yang tidak dapat dikendalikan dicatat sebagai confounding factors.

### 15.2. Kualitas landing page setiap varian

Setiap varian juga harus melewati standar visual craft pada Section 4.4. Varian `after` tidak dinyatakan berhasil hanya karena tidak memiliki defect; hasilnya harus memenuhi visual direction, komposisi, visual anchor, polish, dan motion yang ditetapkan.

Landing page pada setiap varian dapat dinyatakan selesai hanya jika:

- [ ] Produk dijelaskan secara akurat dan tidak disalahartikan sebagai framework atau UI library.
- [ ] Daftar skill sesuai isi repository saat ini.
- [ ] Fungsi dan ruang lingkup setiap skill dijelaskan secara spesifik.
- [ ] Perbandingan tanpa Kurasi dan dengan Kurasi diberi konteks sebagai perbandingan pendekatan, bukan klaim mutlak.
- [ ] `bg.mp4` terdeteksi dan digunakan sebagai hero jika tersedia; atau `bg.jpg` digunakan jika video tidak tersedia.
- [ ] Jika kedua background tidak tersedia, fallback dibuat secara jujur tanpa mengarang file.
- [ ] Seluruh folder `assets/before-after/{skill-slug}/` diperiksa.
- [ ] Screenshot before/after yang tersedia dipasang pada skill yang benar.
- [ ] Screenshot yang tidak tersedia tidak digantikan dengan bukti palsu.
- [ ] Semua section utama mempunyai tujuan dan tidak sekadar mengisi template.
- [ ] Header tidak menduplikasi logo, nama aplikasi, atau judul.
- [ ] Badge, label, separator, dot, dan ikon mempunyai makna.
- [ ] Semua button, link, copy control, accordion, mobile menu, dan video control berfungsi.
- [ ] Desain tidak dipaksakan simetris dan tidak dibuat asimetris secara acak.
- [ ] Visual system konsisten pada seluruh section.
- [ ] Responsif pada phone, tablet, laptop, dan desktop.
- [ ] Tidak ada horizontal overflow yang tidak disengaja.
- [ ] Keyboard navigation dan focus states bekerja.
- [ ] Kontras, alt text, semantics, dan reduced motion diperiksa.
- [ ] Tidak ada data, statistik, testimoni, atau klaim palsu.
- [ ] Build berhasil atau kegagalan dijelaskan secara akurat.
- [ ] Semua hasil verifikasi dilaporkan berdasarkan bukti aktual.
- [ ] Before dan after diambil pada viewport yang sama jika screenshot tersedia.
- [ ] Screenshot output disimpan di folder `evidence/` pada varian yang benar.
- [ ] Manifest before/after menyebutkan skill yang benar-benar dimuat.
- [ ] Comparison page dapat membuka atau menampilkan kedua varian tanpa salah label.
- [ ] Tidak ada klaim bahwa skill menyebabkan perubahan jika ada confounding factor yang tidak dikendalikan.

Jika ada acceptance criterion yang belum terpenuhi, jangan menyatakan seluruh paket eksperimen selesai. Perbaiki jika berada dalam cakupan dan aman dilakukan; jika tidak, dokumentasikan sebagai limitation atau blocked item dan tampilkan statusnya pada `kategori/index.html`.

---

## 16. Mulai pekerjaan

Lakukan langkah berikut secara berurutan. Jangan mulai membuat semua halaman sekaligus sebelum memahami struktur eksperimennya.

1. Periksa struktur repository, README, `design.md`, seluruh skill yang relevan, package manifest, build scripts, dan kondisi Git.
2. Periksa seluruh chat attachments dan aset lokal, terutama `bg.mp4`, `bg.jpg`, serta setiap folder `assets/before-after/{skill-slug}/`.
3. Buat asset manifest dan daftar skill aktual dari repository.
4. Buat rencana eksperimen per kategori sesuai matriks Section 1.2.
5. Pastikan cara mengisolasi kondisi before dan after: gunakan fresh session/worktree atau pulihkan snapshot yang sama sebelum setiap run.
6. Buat baseline yang dibutuhkan. Untuk spesialis, baseline before adalah Core-only. Untuk kategori Core dan `kurasi-all`, baseline before tidak memuat skill Kurasi.
7. Jalankan setiap kategori satu per satu atau secara paralel dalam workspace terpisah. Gunakan prompt, aset, `design.md`, toolchain, viewport, dan input bersama yang identik.
8. Bangun satu landing page lengkap di setiap direktori `before/` dan `after/`. Terapkan konten serta kebutuhan section yang sama; variasikan hanya skill yang ditentukan pada matriks.
9. Untuk Docs Writer, Code Comments, dan QA Auto Suite, hasilkan artifact khusus yang membuktikan kontribusi skill. Jangan memaksakan perbedaan visual jika ruang lingkup skill tidak mengubah visual.
10. Buat `comparison.html` dan `report.md` untuk setiap kategori.
11. Buat `kategori/index.html`, README hasil eksperimen, manifest lintas kategori, dan ringkasan status semua run.
12. Jalankan QA dan verifikasi pada seluruh varian. Jangan hanya menguji halaman indeks.
13. Perbaiki defect yang ditemukan tanpa menimpa bukti eksperimen awal. Catat perbaikan pasca-run secara terpisah dan jalankan ulang pemeriksaan yang terdampak.
14. Berikan laporan final berisi lokasi folder, link preview, status kategori, hasil before/after, evidence, serta limitation.

**Prioritas keputusan:** instruksi eksplisit pengguna dan aset yang ditugaskan, fakta repository aktual, kesetaraan variabel eksperimen, kebutuhan pengguna landing page, design direction proyek, lalu preferensi implementasi. Jangan mengganti aset atau membuat klaim baru hanya karena hasil generik lebih mudah dibuat.

**Hasil yang diminta:** satu direktori `kategori/` yang berisi landing page before/after untuk setiap skill Kurasi yang tersedia, satu hub untuk membuka dan membandingkan seluruh hasil, metadata eksperimen yang dapat ditelusuri, screenshot bukti pada viewport yang konsisten, serta laporan yang menjelaskan perbedaan nyata. Setiap varian harus dapat dijalankan secara terpisah dan tidak boleh saling mencemari hasil eksperimen.

## Micro-interaction, motion, and interaction-polish requirements

Treat micro-interactions as a first-class part of the landing page, not as a final decorative pass. The requested result should feel responsive, refined, contemporary, and alive while remaining readable and accessible. Define shared motion tokens before implementation and use them consistently.

At minimum, evaluate and implement the relevant interactions for: navigation links and active section, primary/secondary buttons, mobile menu, before/after comparison controls, skill category navigation, expandable details/FAQ, copy-install-command buttons, media controls, and any interactive showcase. For each, define trigger, immediate acknowledgement, state transition, actual outcome, failure/recovery, and accessible equivalent.

Use deliberate entrance choreography for the hero and important visual layers, selected section reveals, meaningful hover/pressed feedback, active navigation states, and smooth but restrained state transitions. Do not apply the same fade-up to every element, use perpetual motion, or add parallax simply to make the page look animated. Use transform/opacity where practical, prevent layout shifts, and do not delay navigation or button actions for animation.

Respect `prefers-reduced-motion`; reduced motion must retain the same content, actions, and state feedback. On touch devices, provide pressed/selected feedback and never rely on hover alone. Test every interaction and capture evidence for the rendered states. Use the existing project's motion dependency or CSS first; add a package only for a concrete capability that existing tools cannot reasonably provide.
