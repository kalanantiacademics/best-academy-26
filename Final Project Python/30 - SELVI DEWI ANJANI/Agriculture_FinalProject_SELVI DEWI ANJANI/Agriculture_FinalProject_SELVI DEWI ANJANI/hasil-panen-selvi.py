
import tkinter as tk
from tkinter import ttk, messagebox

# Membuat jendela utama
root = tk.Tk()
root.title("Aplikasi Data Hasil Panen")
root.geometry("850x550")
root.configure(bg="#e8f5e9")

data_panen = []

# Judul aplikasi
judul = tk.Label(
    root,
    text="SISTEM INFORMASI HASIL PANEN",
    font=("Arial", 18, "bold"),
    bg="#2e7d32",
    fg="white",
    pady=15
)
judul.pack(fill="x")

# Frame input
frame = tk.LabelFrame(
    root,
    text="Input Data Panen",
    font=("Arial", 11, "bold"),
    bg="#e8f5e9",
    padx=15,
    pady=10
)
frame.pack(fill="x", padx=20, pady=15)

# Input data
labels = [
    "Nama Petani",
    "Jenis Tanaman",
    "Luas Lahan (m2)",
    "Hasil Panen (kg)",
    "Tanggal Panen"
]

entries = []

for i, label in enumerate(labels):
    tk.Label(
        frame,
        text=label,
        bg="#e8f5e9",
        font=("Arial", 10)
    ).grid(row=i, column=0, sticky="w", pady=5)

    entry = tk.Entry(frame, width=35)
    entry.grid(row=i, column=1, padx=10, pady=5)
    entries.append(entry)


# Fungsi tambah data
def tambah_data():
    nama = entries[0].get()
    tanaman = entries[1].get()
    luas = entries[2].get()
    hasil = entries[3].get()
    tanggal = entries[4].get()

    if not all([nama, tanaman, luas, hasil, tanggal]):
        messagebox.showwarning(
            "Peringatan",
            "Semua data harus diisi!"
        )
        return

    try:
        luas = float(luas)
        hasil = float(hasil)

        if luas <= 0 or hasil < 0:
            raise ValueError

    except ValueError:
        messagebox.showerror(
            "Error",
            "Luas harus lebih dari 0 dan hasil tidak boleh negatif!"
        )
        return

    data = (nama, tanaman, luas, hasil, tanggal)
    data_panen.append(data)

    tabel.insert(
        "",
        "end",
        values=(nama, tanaman, luas, hasil, tanggal)
    )

    hitung_total()

    for entry in entries:
        entry.delete(0, tk.END)


# Fungsi menghitung total panen
def hitung_total():
    total = sum(data[3] for data in data_panen)
    label_total.config(
        text=f"Total Hasil Panen: {total:,.2f} kg"
    )


# Fungsi hapus data
def hapus_data():
    pilihan = tabel.selection()

    if not pilihan:
        messagebox.showwarning(
            "Peringatan",
            "Pilih data yang ingin dihapus!"
        )
        return

    for item in pilihan:
        nilai = tabel.item(item, "values")
        tabel.delete(item)

        for data in data_panen:
            if (
                data[0] == nilai[0]
                and data[1] == nilai[1]
                and data[2] == float(nilai[2])
                and data[3] == float(nilai[3])
                and data[4] == nilai[4]
            ):
                data_panen.remove(data)
                break

    hitung_total()


# Tombol
frame_tombol = tk.Frame(frame, bg="#e8f5e9")
frame_tombol.grid(row=0, column=2, rowspan=5, padx=25)

tk.Button(
    frame_tombol,
    text="Tambah Data",
    command=tambah_data,
    bg="#2e7d32",
    fg="white",
    width=15
).pack(pady=8)

tk.Button(
    frame_tombol,
    text="Hapus Data",
    command=hapus_data,
    bg="#c62828",
    fg="white",
    width=15
).pack(pady=8)


# Tabel data panen
frame_tabel = tk.LabelFrame(
    root,
    text="Daftar Hasil Panen",
    font=("Arial", 11, "bold"),
    bg="#e8f5e9",
    padx=10,
    pady=10
)
frame_tabel.pack(fill="both", expand=True, padx=20)

kolom = (
    "Nama Petani",
    "Tanaman",
    "Luas Lahan",
    "Hasil Panen",
    "Tanggal"
)

tabel = ttk.Treeview(
    frame_tabel,
    columns=kolom,
    show="headings",
    height=8
)

for col in kolom:
    tabel.heading(col, text=col)
    tabel.column(col, width=140, anchor="center")

tabel.pack(fill="both", expand=True)


# Total panen
label_total = tk.Label(
    root,
    text="Total Hasil Panen: 0 kg",
    font=("Arial", 14, "bold"),
    bg="#e8f5e9",
    fg="#1b5e20"
)
label_total.pack(pady=15)

# Menjalankan aplikasi
root.mainloop()
