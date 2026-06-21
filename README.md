# Final Project Grafika Komputer — Semester Genap 2025/2026

## Identitas

| Keterangan | Detail |
|------------|--------|
| Nama  | Muhammad Iqbal Fadel |
| NIM   | 202310370311268 |
| Kelas | Grafika Komputer / E |
| Mata Kuliah | Grafika Komputer |
| Semester | Genap 2025/2026 |

---

## Informasi Tugas

Tugas ini merupakan Final Project mata kuliah Grafika Komputer yang mengharuskan mahasiswa memilih dan mengimplementasikan **3 dari 5 materi** yang telah dipelajari selama perkuliahan. Setiap implementasi harus mencakup perhitungan algoritma secara manual tanpa menggunakan library khusus untuk proses algoritmanya.

**Materi yang dipilih:**

| No | Kode | Materi | Algoritma |
|----|------|--------|-----------|
| 1 | A | Linear | Digital Differential Analyzer (DDA) |
| 2 | C | Color Space | Konversi RGB ke HSV dan sebaliknya |
| 3 | B | Transformasi | Translasi, Scaling, Rotasi, Refleksi, Shearing |

**Ketentuan tugas:**
- Implementasi algoritma tidak menggunakan library eksternal
- Program memiliki alur Input → Proses → Output yang jelas
- Deadline pengumpulan: 10 Juli 2026
- Link pengumpulan: https://forms.gle/6UoyaWDS8p7JU9mc7

---

## Deskripsi Program

Program ini dibangun menggunakan **Python 3.13** dengan antarmuka berbasis teks (command-line) dan dilengkapi visualisasi grafis menggunakan **Tkinter** yang merupakan library bawaan Python. Visualisasi bersifat opsional dan dapat ditampilkan setelah hasil perhitungan algoritma selesai diproses.

Setiap algoritma diimplementasikan dari nol tanpa bantuan library matematika khusus, kecuali modul `math` bawaan Python untuk fungsi trigonometri pada algoritma rotasi.

---

## Struktur Project

```
Grafika-Komputer_Final-Project/
├── main.py              # Menu utama dan navigasi program
├── utils.py             # Modul utilitas untuk validasi input
├── linear.py            # Implementasi algoritma DDA
├── color_space.py       # Implementasi konversi RGB <-> HSV
├── transformasi.py      # Implementasi transformasi 2D
├── visualisasi.py       # Modul visualisasi grafis (Tkinter)
└── README.md            # Dokumentasi project
```

---

## Cara Menjalankan Program

**Persyaratan:**
- Python versi 3.10 ke atas
- Tidak memerlukan instalasi library tambahan

**Langkah menjalankan:**

1. Buka terminal atau command prompt
2. Arahkan ke folder project

```
cd Grafika-Komputer_Final-Project
```

3. Jalankan program

```
python main.py
```

4. Pilih menu sesuai materi yang ingin dijalankan (1, 2, atau 3)
5. Masukkan input sesuai instruksi yang tampil di layar
6. Setelah hasil perhitungan muncul, program akan menawarkan opsi untuk menampilkan visualisasi grafis

---

## Penjelasan Algoritma

### A. Linear — Digital Differential Analyzer (DDA)

DDA adalah algoritma rasterisasi garis yang bekerja dengan cara menghitung pertambahan nilai (increment) pada sumbu X dan Y secara bertahap dari titik awal menuju titik akhir.

**Rumus:**
```
dx      = x2 - x1
dy      = y2 - y1
steps   = max(|dx|, |dy|)
x_inc   = dx / steps
y_inc   = dy / steps
```

Setiap iterasi menambahkan nilai increment ke koordinat sebelumnya, kemudian dibulatkan untuk mendapatkan posisi piksel pada layar.

**Input:** Koordinat titik awal (x1, y1) dan titik akhir (x2, y2)  
**Output:** Daftar titik piksel yang membentuk garis

---

### C. Color Space — RGB ke HSV dan HSV ke RGB

Konversi color space dilakukan untuk mengubah representasi warna dari model RGB (Red, Green, Blue) ke model HSV (Hue, Saturation, Value) dan sebaliknya.

**RGB ke HSV:**
```
R', G', B' = R/255, G/255, B/255
Cmax       = max(R', G', B')
Cmin       = min(R', G', B')
Delta      = Cmax - Cmin

H = 60 * ((G'-B')/Delta % 6)   jika Cmax = R'
H = 60 * ((B'-R')/Delta + 2)   jika Cmax = G'
H = 60 * ((R'-G')/Delta + 4)   jika Cmax = B'

S = Delta / Cmax
V = Cmax
```

**HSV ke RGB:**
```
C = V * S
X = C * (1 - |(H/60) mod 2 - 1|)
m = V - C
```
Nilai R, G, B ditentukan berdasarkan sektor Hue (0-60, 60-120, dst.)

**Input:** Nilai RGB (0–255) atau HSV (H: 0–360, S/V: 0–100)  
**Output:** Hasil konversi beserta representasi warna secara visual

---

### B. Transformasi 2D

Program mengimplementasikan lima jenis transformasi geometri 2D yang bekerja pada satu atau lebih titik koordinat.

| Transformasi | Rumus |
|---|---|
| Translasi | x' = x + tx, y' = y + ty |
| Scaling | x' = x * sx, y' = y * sy |
| Rotasi | x' = x·cos θ − y·sin θ, y' = x·sin θ + y·cos θ |
| Refleksi Sumbu X | x' = x, y' = −y |
| Refleksi Sumbu Y | x' = −x, y' = y |
| Refleksi y = x | x' = y, y' = x |
| Shearing X | x' = x + shx·y, y' = y |
| Shearing Y | x' = x, y' = y + shy·x |

**Input:** Jumlah titik beserta koordinatnya, dan parameter transformasi  
**Output:** Koordinat hasil transformasi beserta visualisasi perbandingan titik asal dan titik hasil

---

## Alur Program

```
Program Dimulai
      |
      v
  Menu Utama
  1. Linear (DDA)
  2. Color Space
  3. Transformasi 2D
  0. Keluar
      |
      v
  User Memilih Menu
      |
      v
  Input dari User
  (koordinat / nilai warna / titik)
      |
      v
  Proses Perhitungan Algoritma
  (tanpa library eksternal)
      |
      v
  Output Ditampilkan di Terminal
  (langkah-langkah perhitungan + hasil akhir)
      |
      v
  Tawaran Visualisasi Grafis (y/n)
      |
      v
  Jika "y" → Jendela Tkinter Terbuka
  Jika "n" → Kembali ke Menu
```

---

*Dokumen ini dibuat sebagai bagian dari Final Project Grafika Komputer Semester Genap 2025/2026.*
