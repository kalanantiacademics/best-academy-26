import customtkinter as ctk
from tkinter import messagebox

# Pengaturan tampilan
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

# Membuat jendela aplikasi
app = ctk.CTk()
app.title("Smart Corn Care")
app.geometry("550x720")

# Judul aplikasi
judul = ctk.CTkLabel(
    app,
    text="🌽 SMART CORN CARE 🌱",
    font=("Arial", 26, "bold")
)
judul.pack(pady=20)

subjudul = ctk.CTkLabel(
    app,
    text="Sistem Perawatan Tanaman Jagung",
    font=("Arial", 15)
)
subjudul.pack(pady=5)

# Input kelembapan tanah
label1 = ctk.CTkLabel(
    app,
    text="Kelembapan tanah sekarang (%)"
)
label1.pack(pady=8)

input_lembap = ctk.CTkEntry(
    app,
    placeholder_text="Contoh: 60"
)
input_lembap.pack(pady=5)

# Input jumlah tongkol sebelumnya
label2 = ctk.CTkLabel(
    app,
    text="Jumlah tongkol sebelumnya"
)
label2.pack(pady=8)

input_lama = ctk.CTkEntry(
    app,
    placeholder_text="Contoh: 10"
)
input_lama.pack(pady=5)

# Input jumlah tongkol sekarang
label3 = ctk.CTkLabel(
    app,
    text="Jumlah tongkol sekarang"
)
label3.pack(pady=8)

input_baru = ctk.CTkEntry(
    app,
    placeholder_text="Contoh: 15"
)
input_baru.pack(pady=5)


# Fungsi pemeriksaan tanaman
def periksa_jagung():

    while True:
        try:
            lembap = float(input_lembap.get())
            tongkol_lama = int(input_lama.get())
            tongkol_baru = int(input_baru.get())

            if (0 <= lembap <= 100
                    and tongkol_lama >= 0
                    and tongkol_baru >= 0):
                break

            else:
                messagebox.showerror(
                    "Peringatan",
                    "Masukkan angka sesuai ketentuan!"
                )
                return

        except ValueError:
            messagebox.showerror(
                "Peringatan",
                "Semua kolom harus diisi dengan angka!"
            )
            return

    # Pemeriksaan kelembapan tanah
    if lembap < 50:
        kondisi = "Tanah terlalu kering"
        saran = "Periksa tanah dan lakukan penyiraman."

    elif lembap <= 70:
        kondisi = "Kelembapan sesuai target simulasi"
        saran = "Pertahankan perawatan tanaman."

    else:
        kondisi = "Tanah terlalu basah"
        saran = "Periksa drainase dan kurangi penyiraman."

    # Pemeriksaan hasil pertanian
    if tongkol_baru > tongkol_lama and 50 <= lembap <= 70:
        hasil = "PERAWATAN BERHASIL!"
        pesan = "Jumlah tongkol bertambah dan kelembapan sesuai."

    elif tongkol_baru > tongkol_lama:
        hasil = "HASIL MENINGKAT"
        pesan = "Tongkol bertambah, tetapi kelembapan perlu diperbaiki."

    elif tongkol_baru == tongkol_lama:
        hasil = "BELUM ADA PENINGKATAN"
        pesan = "Jumlah tongkol masih sama."

    else:
        hasil = "PERAWATAN TIDAK BERHASIL"
        pesan = "Jumlah tongkol berkurang. Periksa perawatan."

    # Menghitung jumlah data menggunakan while
    daftar = [tongkol_lama, tongkol_baru]
    total = 0
    nomor = 0

    while nomor < len(daftar):
        total += daftar[nomor]
        nomor += 1

    # Menampilkan hasil di terminal
    print("===== SMART CORN CARE =====")
    print("Kelembapan tanah:", lembap, "%")
    print("Tongkol sebelumnya:", tongkol_lama)
    print("Tongkol sekarang:", tongkol_baru)
    print("Total data tongkol:", total)
    print("Kondisi tanah:", kondisi)
    print("Saran perawatan:", saran)
    print("Hasil:", hasil)

    # Menampilkan hasil di aplikasi
    hasil_label.configure(
        text=hasil
    )

    detail_label.configure(
        text=(
            f"Kondisi tanah: {kondisi}\n"
            f"Jumlah tongkol: {tongkol_lama} menjadi {tongkol_baru}\n"
            f"Saran: {saran}\n"
            f"Keterangan: {pesan}"
        )
    )


# Tombol pemeriksaan
tombol = ctk.CTkButton(
    app,
    text="PERIKSA TANAMAN JAGUNG",
    command=periksa_jagung,
    width=250,
    height=45
)
tombol.pack(pady=25)

# Tampilan hasil
hasil_label = ctk.CTkLabel(
    app,
    text="HASIL PERAWATAN",
    font=("Arial", 20, "bold")
)
hasil_label.pack(pady=10)

detail_label = ctk.CTkLabel(
    app,
    text="Masukkan data untuk melihat hasil.",
    font=("Arial", 13),
    wraplength=450,
    justify="center"
)
detail_label.pack(pady=15)

# Menjalankan program
print("SMART CORN CARE SIAP DIGUNAKAN!")