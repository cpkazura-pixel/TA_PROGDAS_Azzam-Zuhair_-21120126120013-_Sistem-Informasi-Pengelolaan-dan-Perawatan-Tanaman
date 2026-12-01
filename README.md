<<<<<<< HEAD
<div align="center">

# 🌱 PlantCare

### Sistem Informasi Pengelolaan dan Perawatan Tanaman

*Catat tanamanmu, hitung jadwal siramnya, dan jangan pernah lupa merawatnya lagi.*

[Identitas](#-identitas) • [Tentang](#-tentang) • [Fitur](#-fitur) • [Cara Menjalankan](#-cara-menjalankan) • [Penerapan Modul](#-penerapan-modul-praktikum)

</div>

---

## 👤 Identitas

| | |
|---|---|
| **Nama** | Azzam Zuhair |
| **NIM** | 21120126120013 |
| **Program Studi** | Teknik Komputer, Universitas Diponegoro |
| **Asisten Pembimbing** | Clara Mela Pristina |
| **Mata Kuliah** | Praktikum Pemrograman Dasar 2026 |


## 🌿 Tentang

Siapa pun yang punya banyak tanaman pasti pernah lupa kapan terakhir menyiramnya. Ada yang kekeringan, ada yang kebanyakan air.

**PlantCare** membantu mengatasinya. Aplikasi desktop ini mencatat setiap tanaman, menghitung kapan ia perlu disiram berdasarkan interval yang kamu tentukan, lalu menampilkan statusnya: masih aman, perlu disiram hari ini, atau sudah terlambat.

Proyek ini dibuat sebagai **Tugas Akhir Praktikum Pemrograman Dasar 2026**.

## ✨ Fitur

| | Fitur | Keterangan |
|---|---|---|
| ➕ | **Tambah tanaman** | Nama, jenis (Hias, Buah, Sayur), interval siram, dan pilihan memakai pupuk |
| 📋 | **Daftar tanaman** | Tabel berisi nama, jenis, jadwal siram, dan status |
| 💧 | **Siram** | Mencatat penyiraman hari ini dan menghitung jadwal berikutnya |
| 🧪 | **Pupuk** | Mencatat tanggal pemupukan untuk tanaman yang memakai pupuk |
| ℹ️ | **Info** | Jenis, status, dan tips perawatan sesuai jenis tanaman |
| 🗑️ | **Hapus** | Menghapus tanaman setelah konfirmasi |
| ↩️ | **Batal Hapus** | Mengembalikan tanaman yang terakhir dihapus *(Stack)* |
| 🚿 | **Siram Antrean** | Menyiram tanaman yang perlu disiram satu per satu *(Queue)* |
| 📊 | **Ringkasan** | Jumlah seluruh tanaman dan jumlah yang perlu disiram |
| 💾 | **Simpan otomatis** | Data tersimpan ke file JSON dan terbaca lagi saat program dibuka |
| 🛡️ | **Validasi input** | Nama tidak boleh kosong, interval harus angka lebih dari 0 |

## 🚦 Status Penyiraman

Jadwal siram = tanggal terakhir disiram + interval siram.

| Status | Kondisi |
|---|---|
| ❔ **Belum pernah disiram** | Tanaman baru dan belum pernah dicatat penyiramannya |
| ✅ **Aman** | Jadwal siram masih di masa depan |
| ⏰ **Perlu disiram** | Jadwal siram jatuh hari ini |
| ⚠️ **Terlambat** | Jadwal siram sudah lewat |

## 🚀 Cara Menjalankan

**Kebutuhan:** Python 3.7 atau lebih baru. Tkinter sudah termasuk dalam instalasi Python standar, jadi tidak ada library tambahan yang perlu dipasang.

```bash
# 1. Unduh proyek
git clone https://github.com/<username>/<nama-repo>.git
cd <nama-repo>

# 2. Jalankan
python PlantCare.py
```

File `data_tanaman.json` dibuat otomatis di folder yang sama saat tanaman pertama ditambahkan.

## 🎯 Cara Memakai

1. **Isi formulir**: nama tanaman, jenis, interval siram (hari), dan apakah memakai pupuk.
2. Klik **Tambah Tanaman**. Tanaman muncul di tabel lengkap dengan status dan jadwal siramnya.
3. Pilih tanaman di tabel, lalu klik **Siram** atau **Pupuk** setelah merawatnya.
4. Klik **Siram Antrean** untuk menyiram tanaman yang perlu disiram secara berurutan.
5. Salah hapus? Klik **Batal Hapus**.

## 📁 Struktur Proyek

```
.
├── PlantCare.py        # seluruh program
├── README.md           # dokumentasi
├── .gitignore
└── data_tanaman.json   # dibuat otomatis oleh program (tidak diunggah)
```

## 🧩 Penerapan Modul Praktikum

Program ini menerapkan **8 modul** praktikum Pemrograman Dasar:

| Modul | Penerapan di program |
|---|---|
| **Variabel dan tipe data** | `string` (nama, `FILE_DATA`), `integer` (interval siram), `boolean` (`pakai_pupuk`), `list` (`JENIS_TANAMAN`, daftar tanaman), `dictionary` (`ke_dict`) |
| **Pengkondisian** | Penentuan status di `Tanaman.status()`, pemilihan class di `buat_tanaman()`, validasi input di `tambah()` |
| **Perulangan** | `for` pada `muat_data()`, `buat_antrean()`, dan `tampilkan()` |
| **Function dan method** | Fungsi `muat_data`, `simpan_data`, `buat_tanaman`, `buat_antrean`, serta method pada class `Tanaman` dan `PlantCareApp` |
| **OOP I** | Class `Tanaman` beserta atribut dan method-nya (`siram`, `pupuk`, `jadwal_siram`, `status`) |
| **OOP II** | `TanamanHias`, `TanamanBuah`, `TanamanSayur` mewarisi `Tanaman` (inheritance); `jenis()` dan `info_perawatan()` ditimpa di tiap jenis (polymorphism) |
| **Stack** | Class `Stack` untuk riwayat tanaman yang dihapus |
| **Queue** | Class `Queue` untuk antrean penyiraman |
| **GUI** | Tkinter: `Entry`, `Combobox`, `Button`, `Label`, `Treeview`, dan `messagebox` pada class `PlantCareApp` |

## 🛠️ Teknologi

- **Python 3**: bahasa pemrograman
- **Tkinter**: antarmuka grafis
- **JSON**: penyimpanan data

---

<div align="center">

Dibuat dengan 🌱 untuk Tugas Akhir Praktikum Pemrograman Dasar 2026

</div>
=======
<div align="center">

# 🌱 PlantCare

### Sistem Informasi Pengelolaan dan Perawatan Tanaman

*Catat tanamanmu, hitung jadwal siramnya, dan jangan pernah lupa merawatnya lagi.*

[Identitas](#-identitas) • [Tentang](#-tentang) • [Fitur](#-fitur) • [Cara Menjalankan](#-cara-menjalankan) • [Penerapan Modul](#-penerapan-modul-praktikum)

</div>

---

## 👤 Identitas

| | |
|---|---|
| **Nama** | Azzam Zuhair |
| **NIM** | 21120126120013 |
| **Program Studi** | Teknik Komputer, Universitas Diponegoro |
| **Asisten Pembimbing** | Clara Mela Pristina |
| **Mata Kuliah** | Praktikum Pemrograman Dasar 2026 |


## 🌿 Tentang

Siapa pun yang punya banyak tanaman pasti pernah lupa kapan terakhir menyiramnya. Ada yang kekeringan, ada yang kebanyakan air.

**PlantCare** membantu mengatasinya. Aplikasi desktop ini mencatat setiap tanaman, menghitung kapan ia perlu disiram berdasarkan interval yang kamu tentukan, lalu menampilkan statusnya: masih aman, perlu disiram hari ini, atau sudah terlambat.

Proyek ini dibuat sebagai **Tugas Akhir Praktikum Pemrograman Dasar 2026**.

## ✨ Fitur

| | Fitur | Keterangan |
|---|---|---|
| ➕ | **Tambah tanaman** | Nama, jenis (Hias, Buah, Sayur), interval siram, dan pilihan memakai pupuk |
| 📋 | **Daftar tanaman** | Tabel berisi nama, jenis, jadwal siram, dan status |
| 💧 | **Siram** | Mencatat penyiraman hari ini dan menghitung jadwal berikutnya |
| 🧪 | **Pupuk** | Mencatat tanggal pemupukan untuk tanaman yang memakai pupuk |
| ℹ️ | **Info** | Jenis, status, dan tips perawatan sesuai jenis tanaman |
| 🗑️ | **Hapus** | Menghapus tanaman setelah konfirmasi |
| ↩️ | **Batal Hapus** | Mengembalikan tanaman yang terakhir dihapus *(Stack)* |
| 🚿 | **Siram Antrean** | Menyiram tanaman yang perlu disiram satu per satu *(Queue)* |
| 📊 | **Ringkasan** | Jumlah seluruh tanaman dan jumlah yang perlu disiram |
| 💾 | **Simpan otomatis** | Data tersimpan ke file JSON dan terbaca lagi saat program dibuka |
| 🛡️ | **Validasi input** | Nama tidak boleh kosong, interval harus angka lebih dari 0 |

## 🚦 Status Penyiraman

Jadwal siram = tanggal terakhir disiram + interval siram.

| Status | Kondisi |
|---|---|
| ❔ **Belum pernah disiram** | Tanaman baru dan belum pernah dicatat penyiramannya |
| ✅ **Aman** | Jadwal siram masih di masa depan |
| ⏰ **Perlu disiram** | Jadwal siram jatuh hari ini |
| ⚠️ **Terlambat** | Jadwal siram sudah lewat |

## 🚀 Cara Menjalankan

**Kebutuhan:** Python 3.7 atau lebih baru. Tkinter sudah termasuk dalam instalasi Python standar, jadi tidak ada library tambahan yang perlu dipasang.

```bash
# 1. Unduh proyek
git clone https://github.com/<username>/<nama-repo>.git
cd <nama-repo>

# 2. Jalankan
python PlantCare.py
```

File `data_tanaman.json` dibuat otomatis di folder yang sama saat tanaman pertama ditambahkan.

## 🎯 Cara Memakai

1. **Isi formulir**: nama tanaman, jenis, interval siram (hari), dan apakah memakai pupuk.
2. Klik **Tambah Tanaman**. Tanaman muncul di tabel lengkap dengan status dan jadwal siramnya.
3. Pilih tanaman di tabel, lalu klik **Siram** atau **Pupuk** setelah merawatnya.
4. Klik **Siram Antrean** untuk menyiram tanaman yang perlu disiram secara berurutan.
5. Salah hapus? Klik **Batal Hapus**.

## 📁 Struktur Proyek

```
.
├── PlantCare.py        # seluruh program
├── README.md           # dokumentasi
├── .gitignore
└── data_tanaman.json   # dibuat otomatis oleh program (tidak diunggah)
```

## 🧩 Penerapan Modul Praktikum

Program ini menerapkan **8 modul** praktikum Pemrograman Dasar:

| Modul | Penerapan di program |
|---|---|
| **Variabel dan tipe data** | `string` (nama, `FILE_DATA`), `integer` (interval siram), `boolean` (`pakai_pupuk`), `list` (`JENIS_TANAMAN`, daftar tanaman), `dictionary` (`ke_dict`) |
| **Pengkondisian** | Penentuan status di `Tanaman.status()`, pemilihan class di `buat_tanaman()`, validasi input di `tambah()` |
| **Perulangan** | `for` pada `muat_data()`, `buat_antrean()`, dan `tampilkan()` |
| **Function dan method** | Fungsi `muat_data`, `simpan_data`, `buat_tanaman`, `buat_antrean`, serta method pada class `Tanaman` dan `PlantCareApp` |
| **OOP I** | Class `Tanaman` beserta atribut dan method-nya (`siram`, `pupuk`, `jadwal_siram`, `status`) |
| **OOP II** | `TanamanHias`, `TanamanBuah`, `TanamanSayur` mewarisi `Tanaman` (inheritance); `jenis()` dan `info_perawatan()` ditimpa di tiap jenis (polymorphism) |
| **Stack** | Class `Stack` untuk riwayat tanaman yang dihapus |
| **Queue** | Class `Queue` untuk antrean penyiraman |
| **GUI** | Tkinter: `Entry`, `Combobox`, `Button`, `Label`, `Treeview`, dan `messagebox` pada class `PlantCareApp` |

## 🛠️ Teknologi

- **Python 3**: bahasa pemrograman
- **Tkinter**: antarmuka grafis
- **JSON**: penyimpanan data

---

<div align="center">

Dibuat dengan 🌱 untuk Tugas Akhir Praktikum Pemrograman Dasar 2026

</div>
>>>>>>> 9add83e42f35f499ba75203d950cd0e38db16322
