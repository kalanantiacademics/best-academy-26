
import tkinter as tk
from tkinter import messagebox

def hitung_pendapatan():
    try:
        name = entry_panen.get()
        panen = float(entry_panen.get())
        harga = float(entry_harga.get())

        if not name:
            messagebox.showwarning(
                "Peringatan",
                "Masukkan nama tanaman!"
            )
            return

        if panen < 0 or harga < 0:
            messagebox.showwarning(
                "Peringatan",
                "Angka tidak boleh negatif!"
            )
            return

        pendapatan = panen * harga

        hasil.config(
            text=f"""
Nama Tanaman    : {name}
Jumlah Panen    : {panen:,.2f} kg
Harga Jual/kg   : Rp {harga:,.0f}

PENDAPATAN PERTANIAN:
Rp {pendapatan:,.0f}
"""
        )

    except ValueError:
        messagebox.showerror(
            "Error",
            "Masukkan angka yang valid!"
        )

def reset():
    entry_panen.delete(0, tk.END)
    entry_panen.delete(0, tk.END)
    entry_harga.delete(0, tk.END)
    hasil.config(
        text="Hasil perhitungan akan muncul di sini"
    )

# Jendela utama
root = tk.Tk()
root.title("Penghitung Pendapatan Pertanian")
root.geometry("500x570")
root.configure(bg="#E8F5E9")
root.resizable(False, False)

# Judul
judul = tk.Label(
    root,
    text="🌾 PENGHITUNG PENDAPATAN PERTANIAN",
    font=("Arial", 15, "bold"),
    bg="#2E7D32",
    fg="white",
    pady=18
)
judul.pack(fill="x")

# Frame input
frame = tk.Frame(
    root,
    bg="white",
    padx=25,
    pady=25
)
frame.pack(padx=25, pady=25, fill="x")

def buat_input(label, row):
    tk.Label(
        frame,
        text=label,
        font=("Arial", 11),
        bg="white"
    ).grid(row=row, column=0, sticky="w", pady=12)

    entry = tk.Entry(
        frame,
        font=("Arial", 11),
        width=23
    )
    entry.grid(row=row, column=1, pady=12, padx=10)

    return entry

# Input data
entry_komoditas = buat_input(
    "Nama Tanaman:", 0
)

entry_panen = buat_input(
    "Jumlah Panen (kg):", 1
)

entry_harga = buat_input(
    "Harga Jual/kg (Rp):", 2
)

# Tombol
frame_tombol = tk.Frame(
    root,
    bg="#E8F5E9"
)
frame_tombol.pack(pady=10)

tk.Button(
    frame_tombol,
    text="HITUNG PENDAPATAN",
    command=hitung_pendapatan,
    bg="#2E7D32",
    fg="white",
    font=("Arial", 11, "bold"),
    width=22,
    pady=10
).grid(row=0, column=0, padx=5)

tk.Button(
    frame_tombol,
    text="RESET",
    command=reset,
    bg="#C62828",
    fg="white",
    font=("Arial", 11, "bold"),
    width=10,
    pady=10
).grid(row=0, column=1, padx=5)

# Hasil perhitungan
tk.Label(
    root,
    text="HASIL PERHITUNGAN",
    font=("Arial", 13, "bold"),
    bg="#E8F5E9",
    fg="#1B5E20"
).pack(pady=10)

hasil = tk.Label(
    root,
    text="Hasil perhitungan akan muncul di sini",
    font=("Arial", 11),
    bg="white",
    fg="#333333",
    justify="left",
    anchor="w",
    padx=20,
    pady=20,
    width=43,
    height=9
)
hasil.pack(padx=20, pady=5)

# Footer
tk.Label(
    root,
    text="Aplikasi Pengelolaan Pendapatan Pertanian",
    font=("Arial", 9),
    bg="#E8F5E9",
    fg="gray"
).pack(side="bottom", pady=12)

root.mainloop()
