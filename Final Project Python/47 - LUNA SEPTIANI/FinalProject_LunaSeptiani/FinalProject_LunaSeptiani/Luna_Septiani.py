from tkinter import *
import random

# isi: [deskripsi, waktu panen, tips, berat 1 keranjang (kg)]
data = {
    "Padi": ["Tanaman penghasil beras, makanan pokok kita.", "3-4 bulan setelah tanam", "Jaga air sawah tetap cukup.", 25],
    "Jagung": ["Biji kuning yang bisa direbus, dibakar, atau dijadikan tepung.", "3-4 bulan setelah tanam", "Butuh sinar matahari penuh.", 15],
    "Cabai": ["Buah pedas untuk bumbu masakan.", "2-3 bulan setelah tanam", "Siram teratur, jangan sampai tergenang.", 10],
    "Tomat": ["Buah merah yang segar untuk sayur dan jus.", "2-3 bulan setelah tanam", "Beri penyangga supaya batang tidak patah.", 12]
}

nama_terpilih = ""
keranjang = 0

def pilih(event):
    global nama_terpilih, keranjang
    urutan = listbox.curselection()
    if len(urutan) == 0:
        return
    nama_terpilih = listbox.get(urutan[0])
    keranjang = random.randint(2, 5)
    info = data[nama_terpilih]
    label_info.config(text=info[0] + "\nWaktu panen: " + info[1] + "\nTips: " + info[2])
    label_soal.config(text="Ada " + str(keranjang) + " keranjang " + nama_terpilih + ". Tebak total beratnya (kg)!")
    label_hasil.config(text="")

def tebak():
    if nama_terpilih == "":
        label_hasil.config(text="Pilih tanaman dulu ya")
        return
    if kolom_tebakan.get().isdigit() == False:
        label_hasil.config(text="Tebakan harus berupa angka")
        return
    tebakan = int(kolom_tebakan.get())
    asli = data[nama_terpilih][3] * keranjang
    selisih = abs(asli - tebakan)
    if selisih == 0:
        pesan = "Wow, tepat sekali!"
    elif selisih <= 5:
        pesan = "Hampir tepat!"
    else:
        pesan = "Masih jauh, coba lagi ya"
    label_hasil.config(text="Berat asli: " + str(asli) + " kg\nSelisih tebakanmu: " + str(selisih) + " kg\n" + pesan)

jendela = Tk()
jendela.title("PanenPedia")
jendela.geometry("360x520")

Label(jendela, text="PANENPEDIA", font=("Arial", 14, "bold")).pack(pady=10)

Label(jendela, text="Pilih hasil panen:").pack()
listbox = Listbox(jendela, height=4)
for nama in data:
    listbox.insert(END, nama)
listbox.pack()
listbox.bind("<<ListboxSelect>>", pilih)

label_info = Label(jendela, text="", wraplength=320, justify=LEFT)
label_info.pack(pady=8)

label_soal = Label(jendela, text="", wraplength=320, font=("Arial", 10, "bold"))
label_soal.pack()

kolom_tebakan = Entry(jendela)
kolom_tebakan.pack(pady=5)
Button(jendela, text="Tebak", command=tebak).pack()

label_hasil = Label(jendela, text="", wraplength=320)
label_hasil.pack(pady=8)

jendela.mainloop()
