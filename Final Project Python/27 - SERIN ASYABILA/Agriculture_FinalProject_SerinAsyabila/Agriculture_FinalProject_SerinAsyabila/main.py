import tkinter as tk
from tkinter import messagebox

def hitung():
    try:
        nama = entry_nama.get()
        harvest = float(entry_harvest.get())
        price = float(entry_price.get())

        total = harvest * price

        hasil.config(
            text=f"Tanaman: {nama}\n"
                 f"Total Penghasilan: Rp {total:,.0f}"
        )

    except ValueError:
        messagebox.showerror(
            "Error",
            "Masukkan angka yang benar!"
        )

# Membuat jendela
window = tk.Tk()
window.title("Program Hasil Panen")
window.geometry("400x400")
window.configure(bg="#298088")

# Judul
judul = tk.Label(
    window,
    text="PROGRAM HASIL PANEN",
    font=("Arial", 18, "bold"),
    bg="#F5F2E8"
)
judul.pack(pady=20)

# Nama tanaman
tk.Label(window, text="Nama Tanaman",
         bg="#E8F5F2").pack()
entry_nama = tk.Entry(window)
entry_nama.pack(pady=5)

# Jumlah panen
tk.Label(window, text="Hasil Panen (Kg)",
         bg="#E8F5E9").pack()
entry_harvest = tk.Entry(window)
entry_harvest.pack(pady=5)

# Harga
tk.Label(window, text="Harga per Kg (Rp)",
         bg="#F5ECE8").pack()
entry_price = tk.Entry(window)
entry_price.pack(pady=9)

# Tombol hitung
tk.Button(
    window,
    text="HITUNG PENGHASILAN",
    command=hitung,
    bg="#AF4C4C",
    fg="white"
).pack(pady=20)

# Hasil
hasil = tk.Label(
    window,
    text="Hasil akan muncul di sini",
    bg="#F3E8F5",
    font=("Arial", 23, "bold")
)
hasil.pack(pady=10)

window.mainloop()