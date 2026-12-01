import tkinter as tk
from tkinter import messagebox

def hitung_panen():
    try:
        # Mengambil input dari pengguna dan mengubahnya menjadi angka desimal (float)
        luas = float(entry_luas.get())
        produktivitas = float(entry_produktivitas.get())
        harga = float(entry_harga.get())
        
        # Validasi input tidak boleh negatif atau nol
        if luas <= 0 or produktivitas <= 0 or harga < 0:
            messagebox.showerror("Error", "Nilai harus lebih besar dari 0!")
            return

        # Perhitungan
        total_hasil = luas * produktivitas
        total_pendapatan = total_hasil * harga
        
        # Menampilkan hasil ke label output (dengan pemisah ribuan agar mudah dibaca)
        label_hasil_panen.config(text=f"Estimasi Total Panen: {total_hasil:,.2f} Kg")
        label_pendapatan.config(text=f"Estimasi Pendapatan: Rp {total_pendapatan:,.2f}")
        
    except ValueError:
        messagebox.showerror("Format Salah", "Mohon masukkan angka yang valid!")

def reset_form():
    entry_luas.delete(0, tk.END)
    entry_produktivitas.delete(0, tk.END)
    entry_harga.delete(0, tk.END)
    label_hasil_panen.config(text="Estimasi Total Panen: -")
    label_pendapatan.config(text="Estimasi Pendapatan: -")

# Membuat Jendela Utama (GUI)
root = tk.Tk()
root.title("Aplikasi Penghitung Hasil Panen")
root.geometry("450x520")
root.config(bg="#f4f6f9")
root.resizable(False, False)

# Judul Aplikasi
title_label = tk.Label(root, text="🌾 Kalkulator Hasil Panen", font=("Arial", 16, "bold"), bg="#f4f6f9", fg="#2c3e50")
title_label.pack(pady=20)

# Frame Form Input
frame_form = tk.Frame(root, bg="white", padx=20, pady=20, relief=tk.RAISED, bd=1)
frame_form.pack(padx=20, fill="x")

# Input Luas Lahan
tk.Label(frame_form, text="Luas Lahan (Hektar):", font=("Arial", 10), bg="white", anchor="w").pack(fill="x", pady=2)
entry_luas = tk.Entry(frame_form, font=("Arial", 11), relief=tk.SOLID, bd=1)
entry_luas.pack(fill="x", pady=5)

# Input Produktivitas
tk.Label(frame_form, text="Hasil per Hektar (Kg):", font=("Arial", 10), bg="white", anchor="w").pack(fill="x", pady=2)
entry_produktivitas = tk.Entry(frame_form, font=("Arial", 11), relief=tk.SOLID, bd=1)
entry_produktivitas.pack(fill="x", pady=5)

# Input Harga Jual
tk.Label(frame_form, text="Harga Jual per Kg (Rp):", font=("Arial", 10), bg="white", anchor="w").pack(fill="x", pady=2)
entry_harga = tk.Entry(frame_form, font=("Arial", 11), relief=tk.SOLID, bd=1)
entry_harga.pack(fill="x", pady=5)

# Tombol Hitung
btn_hitung = tk.Button(frame_form, text="Hitung Estimasi", font=("Arial", 11, "bold"), bg="#27ae60", fg="white", cursor="hand2", command=hitung_panen)
btn_hitung.pack(fill="x", pady=(15, 5))

# Tombol Reset
btn_reset = tk.Button(frame_form, text="Reset", font=("Arial", 10), bg="#e74c3c", fg="white", cursor="hand2", command=reset_form)
btn_reset.pack(fill="x", pady=5)

# Frame Hasil Output
frame_hasil = tk.Frame(root, bg="#e8f8f5", padx=20, pady=15, relief=tk.SOLID, bd=1)
frame_hasil.pack(padx=20, pady=15, fill="x")

tk.Label(frame_hasil, text="Hasil Perhitungan:", font=("Arial", 11, "bold"), bg="#e8f8f5", fg="#117a65").pack(anchor="w", pady=2)

label_hasil_panen = tk.Label(frame_hasil, text="Estimasi Total Panen: -", font=("Arial", 10), bg="#e8f8f5", fg="#333")
label_hasil_panen.pack(anchor="w", pady=2)

label_pendapatan = tk.Label(frame_hasil, text="Estimasi Pendapatan: -", font=("Arial", 10, "bold"), bg="#e8f8f5", fg="#27ae60")
label_pendapatan.pack(anchor="w", pady=2)

# Menjalankan Aplikasi
root.mainloop()