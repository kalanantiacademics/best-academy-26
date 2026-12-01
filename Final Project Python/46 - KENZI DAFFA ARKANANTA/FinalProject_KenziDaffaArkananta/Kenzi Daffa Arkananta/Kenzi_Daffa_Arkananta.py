from tkinter import *

# isi: [nama, jenis, siram tiap, sisa siram, pupuk tiap, sisa pupuk]
tanaman = []
hari = 1

def tampilkan():
    listbox.delete(0, END)
    perlu = ""
    for t in tanaman:
        if t[3] <= 0:
            siram = "SIRAM SEKARANG"
        else:
            siram = str(t[3]) + " hari lagi"
        if t[5] <= 0:
            pupuk = "PUPUK SEKARANG"
        else:
            pupuk = str(t[5]) + " hari lagi"
        listbox.insert(END, t[0] + " (" + t[1] + ") | siram: " + siram + " | pupuk: " + pupuk)
        if t[3] <= 0 or t[5] <= 0:
            perlu = perlu + t[0] + ", "
    label_hari.config(text="Hari ke-" + str(hari))
    if perlu == "":
        label_pengingat.config(text="Semua tanaman aman hari ini")
    else:
        label_pengingat.config(text="Perlu dirawat: " + perlu[:-2])

def tambah():
    nama = kolom_nama.get()
    siram = kolom_siram.get()
    pupuk = kolom_pupuk.get()
    if nama == "" or siram.isdigit() == False or pupuk.isdigit() == False:
        label_pengingat.config(text="Isi nama, jadwal siram, dan jadwal pupuk (angka)")
        return
    tanaman.append([nama, jenis.get(), int(siram), int(siram), int(pupuk), int(pupuk)])
    kolom_nama.delete(0, END)
    tampilkan()

def hari_berikutnya():
    global hari
    hari = hari + 1
    for t in tanaman:
        t[3] = t[3] - 1
        t[5] = t[5] - 1
    tampilkan()

def sudah_disiram():
    urutan = listbox.curselection()
    if len(urutan) == 0:
        label_pengingat.config(text="Klik tanaman di daftar dulu ya")
        return
    t = tanaman[urutan[0]]
    t[3] = t[2]
    tampilkan()

def sudah_dipupuk():
    urutan = listbox.curselection()
    if len(urutan) == 0:
        label_pengingat.config(text="Klik tanaman di daftar dulu ya")
        return
    t = tanaman[urutan[0]]
    t[5] = t[4]
    tampilkan()

jendela = Tk()
jendela.title("FloraCare")
jendela.geometry("420x600")

Label(jendela, text="FLORACARE", font=("Arial", 14, "bold")).pack(pady=10)

Label(jendela, text="Nama tanaman:").pack()
kolom_nama = Entry(jendela)
kolom_nama.pack()

Label(jendela, text="Jenis tanaman:").pack()
jenis = StringVar()
jenis.set("Hias")
OptionMenu(jendela, jenis, "Hias", "Sayur", "Buah").pack()

Label(jendela, text="Siram setiap berapa hari?").pack()
kolom_siram = Entry(jendela)
kolom_siram.pack()

Label(jendela, text="Pupuk setiap berapa hari?").pack()
kolom_pupuk = Entry(jendela)
kolom_pupuk.pack()

Button(jendela, text="Tambah Tanaman", command=tambah).pack(pady=5)

label_hari = Label(jendela, text="", font=("Arial", 11, "bold"))
label_hari.pack()

listbox = Listbox(jendela, width=55, height=7)
listbox.pack(pady=5)

Button(jendela, text="Sudah Disiram", command=sudah_disiram).pack()
Button(jendela, text="Sudah Dipupuk", command=sudah_dipupuk).pack(pady=3)
Button(jendela, text="Hari Berikutnya", command=hari_berikutnya).pack()

label_pengingat = Label(jendela, text="", fg="red", wraplength=380)
label_pengingat.pack(pady=8)

tampilkan()
jendela.mainloop()
