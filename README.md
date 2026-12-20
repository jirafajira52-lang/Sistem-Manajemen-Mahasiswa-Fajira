# SISTEM INFORMASI MANAJEMEN MAHASISWA# SISTEM INFORMASI MANAJEMEN MAHASISWA

## Deskripsi Proyek

Sistem Informasi Manajemen Mahasiswa merupakan aplikasi desktop berbasis Python yang dibuat untuk membantu proses pengelolaan data dan aktivitas akademik mahasiswa. Aplikasi ini menggunakan konsep Object Oriented Programming (OOP) dan library Tkinter sebagai antarmuka grafis (GUI).

Aplikasi ini dirancang untuk memudahkan pengguna dalam mengelola data mahasiswa, mencatat nilai mata kuliah, mengatur status akademik, serta melihat riwayat aktivitas yang terjadi.

## Identitas

- **Nama:** [fajira]
- **NIM:** [24105111023]
- **Mata Kuliah:** Pemrograman Berorientasi Objek

## Tujuan

1. Mempermudah pengelolaan data mahasiswa.
2. Mencatat nilai mata kuliah dan menghitung IPK secara otomatis.
3. Mengetahui status akademik mahasiswa (Aktif, Cuti, Lulus, Non-Aktif).
4. Menyimpan riwayat aktivitas selama aplikasi berjalan.
5. Menerapkan konsep Object Oriented Programming (OOP) dalam Python.

## Teknologi yang Digunakan

| Teknologi | Keterangan |
|---|---|
| Python 3 | Bahasa pemrograman utama |
| Tkinter | Library bawaan Python untuk antarmuka grafis (GUI) |
| ttk | Komponen tampilan tambahan Tkinter (tabel, input, combobox) |
| datetime | Mencatat waktu pada riwayat aktivitas |

## Fitur Aplikasi

1. **Dashboard:** menampilkan total mahasiswa, mahasiswa aktif, rata-rata IPK, dan jumlah aktivitas.
2. **Data Mahasiswa:** tambah, ubah, hapus, dan cari data mahasiswa berdasarkan NIM, nama, atau program studi.
3. **Mahasiswa Penerima Beasiswa:** menyimpan jenis beasiswa dan memeriksa syarat IPK minimum.
4. **Nilai & IPK:** input nilai per mata kuliah, konversi otomatis ke huruf dan bobot, serta perhitungan total SKS dan IPK.
5. **Status Akademik:** mengubah status mahasiswa. Nilai hanya dapat dicatat untuk mahasiswa berstatus Aktif.
6. **Riwayat Aktivitas:** mencatat seluruh perubahan data, nilai, dan status beserta waktunya.

## Struktur Class

| Class | Peran |
|---|---|
| `Mahasiswa` | Class induk yang menyimpan data mahasiswa, nilai, dan status |
| `MahasiswaBeasiswa` | Class turunan dari `Mahasiswa` dengan tambahan data beasiswa |
| `ManajemenMahasiswa` | Mengelola kumpulan mahasiswa dan riwayat aktivitas |
| `AplikasiMahasiswa` | Mengatur tampilan GUI dan interaksi pengguna |

## Konsep OOP yang Diterapkan

| No | Konsep | Penerapan pada Program |
|---|---|---|
| 1 | Class dan Object | Class `Mahasiswa`, `MahasiswaBeasiswa`, `ManajemenMahasiswa`, dan `AplikasiMahasiswa`; objek dibuat saat aplikasi berjalan |
| 2 | Attribute dan Method | Atribut seperti `nim`, `nama`, `prodi`, `_status`; method seperti `catat_nilai()`, `ubah_status()`, dan `tampilkan_info()` |
| 3 | Encapsulation | Atribut `_status` dan `_nilai` hanya diubah lewat method yang melakukan validasi, dan dibaca lewat property |
| 4 | Inheritance | `MahasiswaBeasiswa` mewarisi class `Mahasiswa` |
| 5 | Polymorphism | Method `tampilkan_info()` pada `MahasiswaBeasiswa` menimpa (override) method milik `Mahasiswa` |

Penanda `[1]` sampai `[5]` pada komentar di `main.py` menunjukkan letak masing-masing konsep.

## Skala Nilai

| Nilai Angka | Huruf | Bobot |
|---|---|---|
| ≥ 85 | A | 4.0 |
| ≥ 80 | B+ | 3.5 |
| ≥ 70 | B | 3.0 |
| ≥ 65 | C+ | 2.5 |
| ≥ 55 | C | 2.0 |
| ≥ 40 | D | 1.0 |
| < 40 | E | 0.0 |

IPK = Σ (SKS × bobot) ÷ Σ SKS

## Struktur File

```
Tugas-OOP-Fajira/
├── main.py        # Program utama
├── README.md      # Dokumentasi proyek
└── *.png          # Screenshot hasil dan kode
```

## Cara Menjalankan Program

1. Pastikan Python 3.9 atau lebih baru sudah terpasang.
2. Unduh atau clone repository ini.
3. Buka terminal pada folder project.
4. Jalankan perintah:

   ```
   python main.py
   ```

   Jika perintah tersebut tidak dikenali, gunakan:

   ```
   py main.py
   ```

5. Jendela aplikasi akan terbuka. Gunakan menu di sebelah kiri untuk berpindah halaman.

> Catatan: Tkinter sudah termasuk dalam instalasi Python resmi, sehingga tidak perlu menginstal library tambahan. Data disimpan di memori, sehingga kembali ke data awal setiap aplikasi ditutup.

## Tampilan Program

### Dashboard
![Dashboard](hasil%20dasbor.png)

### Data Mahasiswa
![Data Mahasiswa](hasil_data_mahasiswa.png)

### Nilai & IPK
![Nilai dan IPK](hasilnilai.png)

### Status Akademik
![Status Akademik](hasil_status_akademik.png)

### Riwayat Aktivitas
![Riwayat Aktivitas](hasil_riwayat%20_aktivitas.png)

## Cuplikan Kode

### Dashboard
![Kode Dashboard](kode_dasbor.png)

### Data Mahasiswa
![Kode Data Mahasiswa](kode_data_mahasiswa.png)

### Tambah Data
![Kode Tambah Data](kode_tambah_data.png)

### Nilai & IPK
![Kode Nilai dan IPK](kode_nilaiipk.png)

## Kesimpulan

Melalui proyek Sistem Informasi Manajemen Mahasiswa ini, konsep dasar pemrograman berorientasi objek dapat diterapkan pada kasus nyata. Class `Mahasiswa` dan `ManajemenMahasiswa` menjadi cetak biru untuk membuat objek yang merepresentasikan data serta pengelolaannya. Dengan encapsulation, status dan nilai mahasiswa dilindungi sehingga hanya dapat diubah melalui method yang sudah memeriksa kevalidan data. Lewat inheritance, class `MahasiswaBeasiswa` memakai kembali atribut dan perilaku `Mahasiswa` tanpa menulis ulang kodenya, sedangkan polymorphism membuat method `tampilkan_info()` menghasilkan keluaran yang sesuai dengan jenis objeknya. Pemisahan antara logika data dan tampilan antarmuka juga membuat program lebih tertata dan mudah dikembangkan, misalnya dengan menambahkan penyimpanan data ke file atau database.

## Deskripsi Proyek

Sistem Informasi Manajemen Mahasiswa merupakan aplikasi desktop berbasis Python yang dibuat untuk membantu proses pengelolaan data dan aktivitas akademik mahasiswa. Aplikasi ini menggunakan konsep Object Oriented Programming (OOP) dan library Tkinter sebagai antarmuka grafis (GUI).

Aplikasi ini dirancang untuk memudahkan pengguna dalam mengelola data mahasiswa, mencatat nilai mata kuliah, mengatur status akademik, serta melihat riwayat aktivitas yang terjadi.

## Identitas

- **Nama:** [isi nama lengkap]
- **NIM:** [isi NIM]
- **Mata Kuliah:** Pemrograman Berorientasi Objek

## Tujuan

1. Mempermudah pengelolaan data mahasiswa.
2. Mencatat nilai mata kuliah dan menghitung IPK secara otomatis.
3. Mengetahui status akademik mahasiswa (Aktif, Cuti, Lulus, Non-Aktif).
4. Menyimpan riwayat aktivitas selama aplikasi berjalan.
5. Menerapkan konsep Object Oriented Programming (OOP) dalam Python.

## Teknologi yang Digunakan

| Teknologi | Keterangan |
|---|---|
| Python 3 | Bahasa pemrograman utama |
| Tkinter | Library bawaan Python untuk antarmuka grafis (GUI) |
| ttk | Komponen tampilan tambahan Tkinter (tabel, input, combobox) |
| datetime | Mencatat waktu pada riwayat aktivitas |

## Fitur Aplikasi

1. **Dashboard:** menampilkan total mahasiswa, mahasiswa aktif, rata-rata IPK, dan jumlah aktivitas.
2. **Data Mahasiswa:** tambah, ubah, hapus, dan cari data mahasiswa berdasarkan NIM, nama, atau program studi.
3. **Mahasiswa Penerima Beasiswa:** menyimpan jenis beasiswa dan memeriksa syarat IPK minimum.
4. **Nilai & IPK:** input nilai per mata kuliah, konversi otomatis ke huruf dan bobot, serta perhitungan total SKS dan IPK.
5. **Status Akademik:** mengubah status mahasiswa. Nilai hanya dapat dicatat untuk mahasiswa berstatus Aktif.
6. **Riwayat Aktivitas:** mencatat seluruh perubahan data, nilai, dan status beserta waktunya.

## Struktur Class

| Class | Peran |
|---|---|
| `Mahasiswa` | Class induk yang menyimpan data mahasiswa, nilai, dan status |
| `MahasiswaBeasiswa` | Class turunan dari `Mahasiswa` dengan tambahan data beasiswa |
| `ManajemenMahasiswa` | Mengelola kumpulan mahasiswa dan riwayat aktivitas |
| `AplikasiMahasiswa` | Mengatur tampilan GUI dan interaksi pengguna |

## Konsep OOP yang Diterapkan

| No | Konsep | Penerapan pada Program |
|---|---|---|
| 1 | Class dan Object | Class `Mahasiswa`, `MahasiswaBeasiswa`, `ManajemenMahasiswa`, dan `AplikasiMahasiswa`; objek dibuat saat aplikasi berjalan |
| 2 | Attribute dan Method | Atribut seperti `nim`, `nama`, `prodi`, `_status`; method seperti `catat_nilai()`, `ubah_status()`, dan `tampilkan_info()` |
| 3 | Encapsulation | Atribut `_status` dan `_nilai` hanya diubah lewat method yang melakukan validasi, dan dibaca lewat property |
| 4 | Inheritance | `MahasiswaBeasiswa` mewarisi class `Mahasiswa` |
| 5 | Polymorphism | Method `tampilkan_info()` pada `MahasiswaBeasiswa` menimpa (override) method milik `Mahasiswa` |

Penanda `[1]` sampai `[5]` pada komentar di `main.py` menunjukkan letak masing-masing konsep.

## Skala Nilai

| Nilai Angka | Huruf | Bobot |
|---|---|---|
| ≥ 85 | A | 4.0 |
| ≥ 80 | B+ | 3.5 |
| ≥ 70 | B | 3.0 |
| ≥ 65 | C+ | 2.5 |
| ≥ 55 | C | 2.0 |
| ≥ 40 | D | 1.0 |
| < 40 | E | 0.0 |

IPK = Σ (SKS × bobot) ÷ Σ SKS

## Struktur File

```
Tugas-OOP-Fajira/
├── main.py        # Program utama
├── README.md      # Dokumentasi proyek
└── *.png          # Screenshot hasil dan kode
```

## Cara Menjalankan Program

1. Pastikan Python 3.9 atau lebih baru sudah terpasang.
2. Unduh atau clone repository ini.
3. Buka terminal pada folder project.
4. Jalankan perintah:

   ```
   python main.py
   ```

   Jika perintah tersebut tidak dikenali, gunakan:

   ```
   py main.py
   ```

5. Jendela aplikasi akan terbuka. Gunakan menu di sebelah kiri untuk berpindah halaman.

> Catatan: Tkinter sudah termasuk dalam instalasi Python resmi, sehingga tidak perlu menginstal library tambahan. Data disimpan di memori, sehingga kembali ke data awal setiap aplikasi ditutup.

## Tampilan Program

### Dashboard
![Dashboard](hasil%20dasbor.png)

### Data Mahasiswa
![Data Mahasiswa](hasil_data_mahasiswa.png)

### Nilai & IPK
![Nilai dan IPK](hasilnilai.png)

### Status Akademik
![Status Akademik](hasil_status_akademik.png)

### Riwayat Aktivitas
![Riwayat Aktivitas](hasil_riwayat%20_aktivitas.png)

## Cuplikan Kode

### Dashboard
![Kode Dashboard](kode_dasbor.png)

### Data Mahasiswa
![Kode Data Mahasiswa](kode_data_mahasiswa.png)

### Tambah Data
![Kode Tambah Data](kode_tambah_data.png)

### Nilai & IPK
![Kode Nilai dan IPK](kode_nilaiipk.png)

## Kesimpulan

Melalui proyek Sistem Informasi Manajemen Mahasiswa ini, konsep dasar pemrograman berorientasi objek dapat diterapkan pada kasus nyata. Class `Mahasiswa` dan `ManajemenMahasiswa` menjadi cetak biru untuk membuat objek yang merepresentasikan data serta pengelolaannya. Dengan encapsulation, status dan nilai mahasiswa dilindungi sehingga hanya dapat diubah melalui method yang sudah memeriksa kevalidan data. Lewat inheritance, class `MahasiswaBeasiswa` memakai kembali atribut dan perilaku `Mahasiswa` tanpa menulis ulang kodenya, sedangkan polymorphism membuat method `tampilkan_info()` menghasilkan keluaran yang sesuai dengan jenis objeknya. Pemisahan antara logika data dan tampilan antarmuka juga membuat program lebih tertata dan mudah dikembangkan, misalnya dengan menambahkan penyimpanan data ke file atau database.
