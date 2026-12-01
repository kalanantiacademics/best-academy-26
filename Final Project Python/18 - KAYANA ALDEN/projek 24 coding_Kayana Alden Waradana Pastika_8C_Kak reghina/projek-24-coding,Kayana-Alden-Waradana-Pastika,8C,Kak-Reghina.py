
import customtkinter as ctk

# Pengaturan tampilan
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("green")

# Membuat jendela
app = ctk.CTk()
app.title("Monitoring Pertanian Tembakau")
app.geometry("400x450")

# Judul
judul = ctk.CTkLabel(
    app,
    text="MONITORING PERTANIAN TEMBAKAU",
    font=("Arial", 18, "bold")
)
judul.pack(pady=20)

# Input suhu
label1 = ctk.CTkLabel(app, text="Masukkan suhu (°C)")
label1.pack()

suhu = ctk.CTkEntry(app, placeholder_text="Contoh: 28")
suhu.pack(pady=5)

# Input kelembapan tanah
label2 = ctk.CTkLabel(app, text="Kelembapan tanah (%)")
label2.pack()

kelembapan = ctk.CTkEntry(app, placeholder_text="Contoh: 60")
kelembapan.pack(pady=5)

# Fungsi monitoring
def monitoring():
    s = float(suhu.get())
    k = float(kelembapan.get())

    print("=== HASIL MONITORING ===")
    print("Suhu:", s, "°C")
    print("Kelembapan:", k, "%")

    if s > 35:
        hasil_suhu = "Suhu terlalu tinggi"
    elif s < 15:
        hasil_suhu = "Suhu terlalu rendah"
    else:
        hasil_suhu = "Suhu dalam rentang pemantauan"

    if k < 30:
        hasil_tanah = "Tanah kering"
    elif k > 80:
        hasil_tanah = "Tanah terlalu basah"
    else:
        hasil_tanah = "Kelembapan tanah cukup"

    hasil.configure(
        text=hasil_suhu + "\n" + hasil_tanah
    )

    print(hasil_suhu)
    print(hasil_tanah)

# Tombol monitoring
tombol = ctk.CTkButton(
    app,
    text="MONITORING",
    command=monitoring
)
tombol.pack(pady=20)

# Hasil monitoring
hasil = ctk.CTkLabel(
    app,
    text="Hasil monitoring akan muncul di sini",
    font=("Arial", 14)
)
hasil.pack(pady=10)

# Menjalankan aplikasi
app.mainloop()

