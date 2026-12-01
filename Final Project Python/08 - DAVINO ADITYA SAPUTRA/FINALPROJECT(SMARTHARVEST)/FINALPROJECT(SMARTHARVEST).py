import customtkinter as ctk

print("=== SMART HARVEST ===")

app = ctk.CTk()
app.geometry("350x400")

def cek_panen():
    kelembapan = int(input1.get())
    tanaman = int(input2.get())
    buah = int(input3.get())

    if 40 <= kelembapan <= 70 and rata >= 8:
        hasil = "Panen Berhasil!"
    elif 30 <= kelembapan <= 75 and rata >= 4:
        hasil = "Panen Cukup Berhasil"
    else:
        hasil = "Panen Tidak Berhasil"

    print(hasil)
    label.configure(text=hasil)

ctk.CTkLabel(app, text="🌱 SMART HARVEST").pack()

input1 = ctk.CTkEntry(app, placeholder_text="Kelembapan (%)")
input1.pack(pady=5)

input2 = ctk.CTkEntry(app, placeholder_text="Jumlah Tanaman")
input2.pack(pady=5)

input3 = ctk.CTkEntry(app, placeholder_text="Jumlah Buah")
input3.pack(pady=5)

ctk.CTkButton(
    app, text="Cek Panen", command=cek_panen
).pack(pady=10)

label = ctk.CTkLabel(app, text="Hasil Panen")
label.pack()

app.mainloop()

    