import json
import os
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date, timedelta


# Data program
FILE_DATA = "data_tanaman.json"
JENIS_TANAMAN = ["Hias", "Buah", "Sayur"]


# Pengelolaan tanaman
class Tanaman:
    def __init__(self, nama, interval_siram, pakai_pupuk=False,
                 terakhir_siram="-", terakhir_pupuk="-"):
        self.nama = nama
        self.interval_siram = int(interval_siram)
        self.pakai_pupuk = bool(pakai_pupuk)
        self.terakhir_siram = terakhir_siram
        self.terakhir_pupuk = terakhir_pupuk

    def jenis(self):
        return "Umum"

    def info_perawatan(self):
        return "Siram sesuai kebutuhan tanaman."

    def jadwal_siram(self):
        if self.terakhir_siram == "-":
            return date.today()
        tanggal_terakhir = date.fromisoformat(self.terakhir_siram)
        return tanggal_terakhir + timedelta(days=self.interval_siram)

    def status(self):
        selisih = (self.jadwal_siram() - date.today()).days
        if self.terakhir_siram == "-":
            return "Belum pernah disiram"
        elif selisih > 0:
            return "Aman"
        elif selisih == 0:
            return "Perlu disiram"
        else:
            return "Terlambat"

    def perlu_disiram(self):
        return self.jadwal_siram() <= date.today()

    def siram(self):
        self.terakhir_siram = date.today().isoformat()

    def pupuk(self):
        self.terakhir_pupuk = date.today().isoformat()

    def ke_dict(self):
        return {
            "nama": self.nama,
            "jenis": self.jenis(),
            "interval_siram": self.interval_siram,
            "pakai_pupuk": self.pakai_pupuk,
            "terakhir_siram": self.terakhir_siram,
            "terakhir_pupuk": self.terakhir_pupuk
        }


# Jenis tanaman
class TanamanHias(Tanaman):
    def jenis(self):
        return "Hias"

    def info_perawatan(self):
        return "Letakkan di tempat teduh dan siram saat tanah mulai kering."


class TanamanBuah(Tanaman):
    def jenis(self):
        return "Buah"

    def info_perawatan(self):
        return "Pastikan mendapat sinar matahari dan air yang cukup."


class TanamanSayur(Tanaman):
    def jenis(self):
        return "Sayur"

    def info_perawatan(self):
        return "Letakkan di tempat yang mendapat sinar matahari cukup."


# Penyimpanan riwayat dan antrean
class Stack:
    def __init__(self):
        self.data = []

    def push(self, item):
        self.data.append(item)

    def pop(self):
        if not self.data:
            return None
        return self.data.pop()


class Queue:
    def __init__(self):
        self.data = []

    def enqueue(self, item):
        self.data.append(item)

    def dequeue(self):
        if self.kosong():
            return None
        return self.data.pop(0)

    def kosong(self):
        return len(self.data) == 0


# Pengelolaan penyimpanan data
def buat_tanaman(jenis, nama, interval, pakai_pupuk):
    if jenis == "Hias":
        return TanamanHias(nama, interval, pakai_pupuk)
    elif jenis == "Buah":
        return TanamanBuah(nama, interval, pakai_pupuk)
    else:
        return TanamanSayur(nama, interval, pakai_pupuk)


def muat_data():
    daftar = []
    if not os.path.exists(FILE_DATA):
        return daftar

    try:
        with open(FILE_DATA, "r", encoding="utf-8") as file:
            data = json.load(file)
            for item in data:
                tanaman = buat_tanaman(
                    item["jenis"], item["nama"], item["interval_siram"],
                    item["pakai_pupuk"]
                )
                tanaman.terakhir_siram = item["terakhir_siram"]
                tanaman.terakhir_pupuk = item["terakhir_pupuk"]
                daftar.append(tanaman)
    except (ValueError, KeyError, OSError):
        messagebox.showwarning("Data", "Data tersimpan tidak dapat dibaca.")
    return daftar


def simpan_data(daftar):
    with open(FILE_DATA, "w", encoding="utf-8") as file:
        data = [tanaman.ke_dict() for tanaman in daftar]
        json.dump(data, file, indent=4)


def buat_antrean(daftar):
    antrean = Queue()
    for tanaman in daftar:
        if tanaman.perlu_disiram():
            antrean.enqueue(tanaman)
    return antrean


# Tampilan aplikasi
class PlantCareApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PlantCare - Perawatan Tanaman")
        self.root.geometry("720x520")
        self.root.configure(bg="#F1F7EE")

        self.daftar = muat_data()
        self.antrean = Queue()
        self.riwayat_hapus = Stack()

        tk.Label(
            root,
            text="PLANTCARE",
            font=("Arial", 20, "bold"),
            bg="#F1F7EE",
            fg="#2E5E3A"
        ).pack(pady=10)

        tk.Label(
            root,
            text="Sistem Informasi Pengelolaan dan Perawatan Tanaman",
            bg="#F1F7EE"
        ).pack()

        form = tk.Frame(root, bg="#F1F7EE")
        form.pack(pady=12)

        tk.Label(
            form, text="Nama tanaman", bg="#F1F7EE"
        ).grid(row=0, column=0, padx=5, pady=5, sticky="w")

        self.ent_nama = tk.Entry(form, width=20)
        self.ent_nama.grid(row=0, column=1, padx=5)

        tk.Label(
            form, text="Jenis", bg="#F1F7EE"
        ).grid(row=0, column=2, padx=5)

        self.cb_jenis = ttk.Combobox(
            form, values=JENIS_TANAMAN, state="readonly", width=12
        )
        self.cb_jenis.current(0)
        self.cb_jenis.grid(row=0, column=3, padx=5)

        tk.Label(
            form, text="Interval siram (hari)", bg="#F1F7EE"
        ).grid(row=1, column=0, padx=5, pady=5, sticky="w")

        self.ent_interval = tk.Entry(form, width=20)
        self.ent_interval.insert(0, "2")
        self.ent_interval.grid(row=1, column=1, padx=5)

        tk.Label(
            form, text="Menggunakan pupuk?", bg="#F1F7EE"
        ).grid(row=1, column=2, padx=5)

        self.cb_pupuk = ttk.Combobox(
            form, values=["Ya", "Tidak"], state="readonly", width=12
        )
        self.cb_pupuk.current(1)
        self.cb_pupuk.grid(row=1, column=3, padx=5)

        tk.Button(
            form,
            text="Tambah Tanaman",
            command=self.tambah,
            bg="#4C8C4A",
            fg="white"
        ).grid(row=2, column=0, columnspan=4, pady=8)

        tk.Label(
            root,
            text="Daftar Tanaman",
            bg="#F1F7EE",
            font=("Arial", 11, "bold")
        ).pack()

        self.tabel = ttk.Treeview(
            root,
            columns=("nama", "jenis", "jadwal", "status"),
            show="headings",
            height=8
        )

        self.tabel.heading("nama", text="Nama")
        self.tabel.heading("jenis", text="Jenis")
        self.tabel.heading("jadwal", text="Jadwal Siram")
        self.tabel.heading("status", text="Status")
        self.tabel.pack(fill="x", padx=15, pady=8)

        tombol = tk.Frame(root, bg="#F1F7EE")
        tombol.pack(pady=5)

        tk.Button(
            tombol, text="Siram", command=self.siram
        ).pack(side="left", padx=4)

        tk.Button(
            tombol, text="Pupuk", command=self.pupuk
        ).pack(side="left", padx=4)

        tk.Button(
            tombol, text="Info", command=self.info
        ).pack(side="left", padx=4)

        tk.Button(
            tombol, text="Hapus", command=self.hapus
        ).pack(side="left", padx=4)

        tk.Button(
            tombol, text="Batal Hapus", command=self.batal_hapus
        ).pack(side="left", padx=4)

        tk.Button(
            tombol, text="Siram Antrean", command=self.siram_antrean
        ).pack(side="left", padx=4)

        self.lbl_ringkasan = tk.Label(
            root, bg="#F1F7EE", fg="#2E5E3A"
        )
        self.lbl_ringkasan.pack(pady=8)

        self.tampilkan()

    def tanaman_terpilih(self):
        pilihan = self.tabel.selection()
        if not pilihan:
            messagebox.showwarning(
                "Peringatan", "Pilih tanaman terlebih dahulu."
            )
            return None
        return self.daftar[int(pilihan[0])]

    def tambah(self):
        nama = self.ent_nama.get().strip()

        try:
            interval = int(self.ent_interval.get())
            if nama == "" or interval <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Input tidak valid",
                "Isi nama dan interval dengan benar."
            )
            return

        pakai_pupuk = self.cb_pupuk.get() == "Ya"

        tanaman = buat_tanaman(
            self.cb_jenis.get(), nama, interval, pakai_pupuk
        )

        self.daftar.append(tanaman)
        self.ent_nama.delete(0, "end")
        self.simpan_dan_tampilkan()

    def siram(self):
        tanaman = self.tanaman_terpilih()
        if tanaman:
            tanaman.siram()
            self.simpan_dan_tampilkan()

    def pupuk(self):
        tanaman = self.tanaman_terpilih()
        if tanaman:
            if not tanaman.pakai_pupuk:
                messagebox.showinfo(
                    "Informasi",
                    "Tanaman ini tidak menggunakan pupuk."
                )
            else:
                tanaman.pupuk()
                self.simpan_dan_tampilkan()

    def info(self):
        tanaman = self.tanaman_terpilih()
        if tanaman:
            messagebox.showinfo(
                "Info Tanaman",
                f"Nama: {tanaman.nama}\n"
                f"Jenis: {tanaman.jenis()}\n"
                f"Status: {tanaman.status()}\n"
                f"Perawatan: {tanaman.info_perawatan()}"
            )

    def hapus(self):
        tanaman = self.tanaman_terpilih()

        if tanaman and messagebox.askyesno(
            "Hapus", f"Hapus {tanaman.nama}?"
        ):
            self.daftar.remove(tanaman)
            self.riwayat_hapus.push(tanaman)
            self.simpan_dan_tampilkan()

    def batal_hapus(self):
        tanaman = self.riwayat_hapus.pop()

        if tanaman is None:
            messagebox.showinfo(
                "Batal Hapus",
                "Tidak ada tanaman yang bisa dikembalikan."
            )
        else:
            self.daftar.append(tanaman)
            self.simpan_dan_tampilkan()

    def siram_antrean(self):
        if self.antrean.kosong():
            self.antrean = buat_antrean(self.daftar)

        tanaman = self.antrean.dequeue()

        if tanaman is None:
            messagebox.showinfo(
                "Antrean",
                "Tidak ada tanaman yang perlu disiram."
            )
            return

        tanaman.siram()
        self.simpan_dan_tampilkan()

        messagebox.showinfo(
            "Antrean",
            f"{tanaman.nama} berhasil disiram."
        )

    def tampilkan(self):
        for item in self.tabel.get_children():
            self.tabel.delete(item)

        jumlah_perlu_siram = 0

        for indeks, tanaman in enumerate(self.daftar):
            jadwal = tanaman.jadwal_siram().isoformat()
            status = tanaman.status()

            if tanaman.perlu_disiram():
                jumlah_perlu_siram += 1

            self.tabel.insert(
                "",
                "end",
                iid=str(indeks),
                values=(
                    tanaman.nama,
                    tanaman.jenis(),
                    jadwal,
                    status
                )
            )

        self.lbl_ringkasan.config(
            text=(
                f"Total tanaman: {len(self.daftar)} | "
                f"Perlu disiram: {jumlah_perlu_siram}"
            )
        )

    def simpan_dan_tampilkan(self):
        simpan_data(self.daftar)
        self.tampilkan()


# Menjalankan aplikasi
if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    root = tk.Tk()
    aplikasi = PlantCareApp(root)
    root.mainloop()
