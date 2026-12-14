---
name: laporan-praktikum-builder
description: Membuat laporan praktikum akademik dalam format Microsoft Word (.docx) secara otomatis dari modul praktikum PDF, file kode program (.zip atau file terpisah), dan/atau tangkapan layar (screenshot). Mendukung shortcut perintah mata kuliah (Struktur Data / sd, Strategi dan Simulasi Algoritma / ssa) maupun menu pilihan template. Gunakan skill ini ketika pengguna memanggil /laporan-praktikum-builder atau mengunggah file modul/kode untuk membuat laporan praktikum.
---

# Laporan Praktikum Builder

## Alur Kerja & Logika Deteksi Input

**Ikuti langkah-langkah berikut secara berurutan:**

### Langkah 1: Deteksi Mata Kuliah & Pemilihan Template

**PENTING:** Jika folder `references/` tidak berisi file template (karena limitasi upload nested zip di Claude.ai), minta pengguna mendownload template dari GitHub Release atau upload template sendiri.

Periksa argumen perintah atau teks prompt pengguna (case-insensitive):

- **Jika mengandung `struktur data` atau `sd`:** Otomatis pilih `references/template_struktur_data.docx` (jika ada) atau minta pengguna upload template, lalu lanjut ke Langkah 2.
- **Jika mengandung `strategi`, `strategi dan simulasi algoritma`, atau `ssa`:** Otomatis pilih `references/template_strategi_algoritma.docx` (jika ada) atau minta pengguna upload template, lalu lanjut ke Langkah 2.
- **Jika pengguna mengunggah file `.docx` template kustom:** Gunakan file `.docx` tersebut dan langsung lanjut ke Langkah 2.
- **Jika pengguna hanya mengetik `/laporan-praktikum-builder`** (tanpa menyebutkan mata kuliah atau mengunggah template `.docx`), **BERHENTI SEJENAK** dan tampilkan pertanyaan:

  > Pilih mata kuliah praktikum yang ingin dibuatkan laporannya:
  > 
  > 1. Struktur Data
  > 2. Strategi dan Simulasi Algoritma
  > 
  > (Atau gunakan template kustom yang Anda unggah)

  Tunggu respons pengguna sebelum melanjutkan ke Langkah 2.

### Langkah 2: Pemindaian Input Fleksibel

Semua input bersifat **opsional** dan dapat dikombinasikan. Periksa file yang diunggah:

#### 1. Modul Praktikum (PDF)
- Ekstrak judul praktikum, materi dasar, komponen/sintaks, serta studi kasus atau soal praktikum.

#### 2. Kode Program (Opsional)
- Bisa berupa `.zip` atau file terpisah (`.java`, `.py`, `.cpp`, `.c`, dll.)
- Jika `.zip`, ekstrak isinya terlebih dahulu
- Identifikasi dan pisahkan **Program Original** dan **Program Modifikasi** berdasarkan:
  - Nama folder (mis: `original/`, `modifikasi/`)
  - Nama file (mis: `Stack.java` vs `StackModified.java`)
  - Perbedaan logika kode

**Fallback jika tidak ada file kode:**
- Ambil contoh kode dari modul PDF (jika ada)
- Atau buatkan kode implementasi sesuai instruksi modul PDF
- Pastikan laporan tetap lengkap dengan implementasi kode

#### 3. Screenshot Kode & Output (Opsional)
- Jika ada gambar screenshot, cocokkan ke bagian Source Code atau Output Program masing-masing nomor program

**Fallback jika tidak ada screenshot:**
- Jangan biarkan bagian program kosong
- Tampilkan kode dalam code block berbingkai di dokumen Word:
  - Font monospace (Courier New/Consolas)
  - Border tipis
  - Background abu-abu muda
- Tuliskan simulasi/hasil output terminal dalam blok teks monospace
- Pastikan laporan tetap siap dikumpulkan

### Langkah 3: Penyusunan Konten & Eksekusi Skrip

#### Struktur Laporan:
1. **Cover** (dari template)
2. **Judul Praktikum:** `PRAKTIKUM [No] : [Topik]`
3. **1. Materi Singkat**
   - A. Definisi dan Fungsi
   - B. Komponen Utama / Sintaks Dasar
   - C. Kelebihan & Kekurangan
4. **2. Langkah-langkah Pembuatan Program**
   - A. Program 1
     - Program Original
     - Program Modifikasi
   - B. Program 2
     - Program Original
     - Program Modifikasi
   - (dst.)

#### Eksekusi:
1. Susun semua data ke dalam file JSON sementara
2. Jalankan:
   ```bash
   python3 scripts/generate_report.py --data <path_json> --template <path_template_terpilih> --output <nama_file_output>.docx
   ```

## Format Output

- Font utama: Times New Roman 12pt
- Spasi: 1.5
- Perataan: Justify untuk paragraf penjelasan
- Heading tetap mengikuti style dari template

### Format Caption Gambar (WAJIB):

**PENTING:** Semua caption HARUS diawali dengan kata **"Gambar"** (tidak boleh "Kode" atau "Output" di awal). Penomoran berurutan secara global dalam satu laporan.

Format caption yang WAJIB digunakan:

1. **Source Code Original:**
   `Gambar [No_Praktikum].[Urutan] Source Code Program [No_Program]`
   
   Contoh: `Gambar 5.1 Source Code Program 1`

2. **Output Program Original:**
   `Gambar [No_Praktikum].[Urutan] Output Program [No_Program]`
   
   Contoh: `Gambar 5.2 Output Program 1`

3. **Source Code Modifikasi:**
   `Gambar [No_Praktikum].[Urutan] Source Code Modifikasi [No_Modif] Program [No_Program]`
   
   Contoh: `Gambar 5.3 Source Code Modifikasi 1 Program 1`

4. **Output Modifikasi:**
   `Gambar [No_Praktikum].[Urutan] Output Modifikasi [No_Modif] Program [No_Program]`
   
   Contoh: `Gambar 5.4 Output Modifikasi 1 Program 1`

**Aturan Penomoran:**
- `[No_Praktikum]` = Nomor praktikum dari judul (contoh: "PRAKTIKUM 5" → gunakan "5")
- `[Urutan]` = Urutan global gambar dalam laporan (1, 2, 3, 4, ...)
- `[No_Program]` = Nomor program (1, 2, 3, ...)
- `[No_Modif]` = Nomor modifikasi untuk program yang sama (1, 2, 3, ...)

**DILARANG KERAS:**
- ❌ Menggunakan awalan "Kode" (contoh: ~~"Kode 5.1 ..."~~)
- ❌ Menggunakan awalan "Output" tanpa "Gambar" (contoh: ~~"Output 5.2 ..."~~)
- ✅ Semua caption WAJIB diawali "Gambar"

### Tampilan Konten:

- **Screenshot:** maksimal lebar 5.5 inches, rata tengah, dengan caption miring di bawah gambar
- **Code block (tanpa screenshot):** Font Courier New/Consolas 10pt, border tipis, background abu-abu muda, dengan caption miring di bawah blok kode (sama seperti screenshot)
- **Properti XML `keep_with_next = True`** pada heading, gambar, code block, dan caption untuk mencegah halaman kosong

## Contoh Perintah

- `/laporan-praktikum-builder sd` - Langsung gunakan template Struktur Data
- `/laporan-praktikum-builder ssa` - Langsung gunakan template Strategi Algoritma
- `/laporan-praktikum-builder` - Tampilkan menu pilihan template
- Upload file `.docx` sendiri untuk menggunakan template kustom
