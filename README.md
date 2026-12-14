# Laporan Praktikum Builder

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Portable](https://img.shields.io/badge/portable-Claude%20%7C%20Kiro-green.svg)](https://github.com)

Agent Skill untuk membuat laporan praktikum akademik dalam format Microsoft Word (.docx) secara otomatis. Mendukung berbagai sumber input (PDF modul, kode program, screenshot) dan template fleksibel.

**🎯 100% Portable** - Siap pakai di Claude.ai, Claude Desktop, Claude Code, dan Kiro IDE tanpa konfigurasi tambahan.

## Fitur Utama

- ✅ **Multi-Input Support:** PDF modul, file kode (.java, .py, .cpp, .c, .zip), dan screenshot
- ✅ **Fleksibel:** Semua input bersifat opsional - bisa hanya PDF saja, PDF + kode, atau kombinasi lengkap
- ✅ **Shortcut Perintah:** `sd` untuk Struktur Data, `ssa` untuk Strategi Algoritma
- ✅ **Template Kustom:** Dukung upload template .docx sendiri
- ✅ **Auto-Fallback:** Jika tidak ada screenshot, kode ditampilkan dalam code block rapi
- ✅ **Portable:** Siap pakai di Claude.ai, Claude Code, maupun Kiro IDE

## Quick Start

### Di Claude.ai atau Claude Desktop

**⚠️ Important:** Claude.ai tidak mengizinkan nested zip files (.docx adalah zip file). Gunakan salah satu opsi:

**Option 1: Skill Only + Upload Templates Manually (Recommended)**
1. Download `laporan-praktikum-builder-claude.zip` dari [Releases](../../releases)
2. Download template files terpisah:
   - `template_struktur_data.docx`
   - `template_strategi_algoritma.docx`
3. Upload `laporan-praktikum-builder-claude.zip` ke Claude
4. Saat menggunakan skill, upload template .docx bersamaan dengan modul PDF

**Option 2: Full Package untuk Kiro IDE**
1. Download `laporan-praktikum-builder.zip` (berisi templates)
2. Extract ke `.kiro/skills/`
3. Gunakan langsung tanpa upload template manual

### Di Kiro IDE

1. Clone repository ini atau extract skill ke `.kiro/skills/`
   ```bash
   cd .kiro/skills/
   git clone <repo-url> laporan-praktikum-builder
   ```

2. Skill otomatis terdeteksi oleh Kiro

## Perintah

### Shortcut Langsung

```
/laporan-praktikum-builder sd
```
Langsung gunakan template Struktur Data.

```
/laporan-praktikum-builder ssa
```
Langsung gunakan template Strategi dan Simulasi Algoritma.

### Menu Interaktif

```
/laporan-praktikum-builder
```
Tampilkan menu pilihan mata kuliah.

### Template Kustom

Upload file `.docx` template sendiri bersamaan dengan perintah:
```
/laporan-praktikum-builder
[Upload: template_saya.docx]
```

## Input yang Didukung

### 1. Modul Praktikum (PDF)
- Ekstrak judul, materi, komponen, dan studi kasus
- **Wajib** untuk mendapatkan konteks praktikum

### 2. Kode Program (Opsional)

Support berbagai format:
- **File ZIP:** Ekstrak otomatis, pisahkan Original vs Modifikasi berdasarkan struktur folder
- **File Terpisah:** `.java`, `.py`, `.cpp`, `.c`, dll.

**Contoh struktur ZIP:**
```
tugas-praktikum.zip
├── original/
│   └── Stack.java
└── modifikasi/
    └── StackModified.java
```

Atau:
```
tugas-praktikum.zip
├── Stack.java          # Otomatis terdeteksi sebagai original
└── StackModified.java  # Otomatis terdeteksi sebagai modifikasi
```

**Fallback:** Jika tidak ada file kode, sistem akan:
1. Ambil contoh kode dari PDF modul (jika ada)
2. Atau generate implementasi sesuai instruksi modul

### 3. Screenshot (Opsional)

Upload gambar screenshot kode atau output:
- Format: `.png`, `.jpg`, `.jpeg`
- Otomatis dicocokkan ke program yang sesuai
- Ditampilkan dengan caption italic `Gambar X.Y ...`
- Maksimal lebar 5.5 inches, proporsional

**Fallback:** Jika tidak ada screenshot:
- Kode ditampilkan dalam code block dengan border
- Font monospace (Courier New 10pt)
- Background abu-abu muda
- Output ditampilkan dalam blok teks monospace

## Contoh Penggunaan

### Skenario 1: Lengkap dengan Screenshot

```
/laporan-praktikum-builder sd

[Upload Files:]
- Modul_Stack_Queue.pdf
- kode_program.zip
- screenshot_code_1.png
- screenshot_output_1.png
- screenshot_code_2.png
- screenshot_output_2.png
```

Hasil: Laporan lengkap dengan gambar screenshot.

### Skenario 2: Hanya PDF + Kode (Tanpa Screenshot)

```
/laporan-praktikum-builder struktur data

[Upload Files:]
- Modul_Stack_Queue.pdf
- Stack.java
- StackModified.java
```

Hasil: Kode ditampilkan dalam code block rapi di dalam dokumen Word.

### Skenario 3: Hanya PDF (Generate Kode Otomatis)

```
/laporan-praktikum-builder sd

[Upload Files:]
- Modul_Linked_List.pdf
```

Hasil: Sistem akan ambil kode dari PDF atau generate implementasi sesuai instruksi modul.

### Skenario 4: Template Kustom

```
/laporan-praktikum-builder

[Upload Files:]
- template_kuliah_saya.docx
- Modul_Binary_Tree.pdf
- code.zip
```

Hasil: Menggunakan template kustom yang diupload.

## Struktur Output

Dokumen Word yang dihasilkan:

1. **Cover** (dari template)
2. **PRAKTIKUM [No] : [Topik]**
3. **1. Materi Singkat**
   - A. Definisi dan Fungsi
   - B. Komponen Utama / Sintaks Dasar
   - C. Kelebihan & Kekurangan
4. **2. Langkah-langkah Pembuatan Program**
   - A. Program 1
     - Program Original (Source Code + Output)
     - Program Modifikasi (Source Code + Output)
   - B. Program 2 (dst.)

## Format Dokumen

- **Font:** Times New Roman 12pt
- **Spasi:** 1.5
- **Alignment:** Justify
- **Margin:** Sesuai template
- **Header/Footer:** Sesuai template
- **Keep With Next:** Aktif untuk mencegah halaman kosong

## Mengganti Template

Untuk mengganti template default:

1. Buka folder `.kiro/skills/laporan-praktikum-builder/references/`
2. Replace file:
   - `template_struktur_data.docx`
   - `template_strategi_algoritma.docx`
3. Pastikan template memiliki:
   - Cover page dengan placeholder `[NAMA MAHASISWA]`, `[NIM]`, `[KELAS]`, `[TAHUN]`
   - Style heading yang konsisten
   - Margin dan format yang diinginkan

## Dependencies

Skrip Python membutuhkan:
```bash
pip install -r requirements.txt
```

**Package yang dibutuhkan:**
- `python-docx>=0.8.11` - Manipulasi dokumen Word
- `Pillow>=9.0.0` - Pemrosesan gambar

*Note: Dependencies ini sudah terinstall otomatis di Claude.ai dan Kiro IDE.*

## Development

### Setup Local Development

```bash
# Clone repository
git clone <repo-url>
cd laporan-praktikum-builder

# Install dependencies
pip install -r requirements.txt

# Test generator script
python3 .kiro/skills/laporan-praktikum-builder/scripts/generate_report.py \
  --data examples/example_data.json \
  --template .kiro/skills/laporan-praktikum-builder/references/template_struktur_data.docx \
  --output test_output.docx
```

### Build Release Package

Untuk membuat file `.zip` yang siap diupload ke Claude.ai:

```bash
python3 build_release.py
```

Hasil: `laporan-praktikum-builder.zip` di root folder.

## Project Structure

```
laporan-praktikum-builder/
├── .kiro/
│   └── skills/
│       └── laporan-praktikum-builder/
│           ├── SKILL.md                    # AI Agent instructions
│           ├── scripts/
│           │   └── generate_report.py      # Core generator
│           └── references/
│               ├── template_struktur_data.docx
│               └── template_strategi_algoritma.docx
├── examples/
│   ├── example_data.json                   # Sample JSON data
│   └── README.md                           # Examples documentation
├── build_release.py                        # Package builder script
├── requirements.txt                        # Python dependencies
├── README.md                               # This file
├── LICENSE                                 # MIT License
├── CONTRIBUTING.md                         # Contribution guidelines
└── CHANGELOG.md                            # Version history
```

## Troubleshooting

### Error: "Template file not found"
- Pastikan file template ada di folder `references/`
- Periksa nama file: `template_struktur_data.docx` atau `template_strategi_algoritma.docx`

### Error: "Could not add image"
- Periksa format gambar (harus `.png`, `.jpg`, atau `.jpeg`)
- Pastikan file tidak corrupt

### Halaman kosong muncul di tengah dokumen
- Ini seharusnya tidak terjadi karena `keep_with_next` aktif
- Jika terjadi, cek apakah template memiliki page break manual

### Kode tidak terlihat rapi
- Pastikan menggunakan font monospace (Courier New/Consolas)
- Periksa apakah border dan background diterapkan

### Dependencies tidak terinstall
```bash
# Manual install
pip install python-docx Pillow

# Atau dari requirements.txt
pip install -r requirements.txt
```

## Contributing

Kontribusi sangat diterima! Silakan baca [CONTRIBUTING.md](CONTRIBUTING.md) untuk panduan lengkap.

### Quick Links
- [Report Bugs](../../issues)
- [Request Features](../../issues)
- [Submit Pull Request](../../pulls)
- [View Changelog](CHANGELOG.md)

## Lisensi

MIT License - bebas digunakan dan dimodifikasi. Lihat [LICENSE](LICENSE) untuk detail lengkap.

## Acknowledgments

- Template dokumen menggunakan standar format akademik Indonesia
- Terinspirasi dari kebutuhan mahasiswa untuk otomasi laporan praktikum
- Dibuat dengan ❤️ untuk komunitas pendidikan Indonesia

## Support

Jika skill ini membantu Anda:
- ⭐ Star repository ini di GitHub
- 📢 Share ke teman-teman Anda
- 🐛 Laporkan bug atau request fitur di Issues
- 💡 Kontribusi code atau dokumentasi
