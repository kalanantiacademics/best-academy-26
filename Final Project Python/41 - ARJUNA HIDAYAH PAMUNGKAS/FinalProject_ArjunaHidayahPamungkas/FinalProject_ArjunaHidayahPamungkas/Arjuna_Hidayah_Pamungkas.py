from tkinter import *

# isi: [siram tiap berapa hari, pupuk tiap berapa hari]
jadwal = {"Tanaman hias": [3, 14], "Sukulen": [10, 30], "Sayuran": [1, 7]}

def lihat_jadwal():
    nama = kolom_nama.get()
    hari = kolom_hari.get()
    if nama == "" or hari.isdigit() == False:
        label_jadwal.config(text="Isi nama tanaman dan hari (angka) dulu ya")
        return
    siram = jadwal[jenis.get()][0]
    pupuk = jadwal[jenis.get()][1]
    teks = "Jadwal " + nama + " (" + jenis.get() + ")\n"
    teks = teks + "- Siram setiap " + str(siram) + " hari\n"
    teks = teks + "- Pupuk setiap " + str(pupuk) + " hari\n"
    if int(hari) >= siram:
        teks = teks + "PENGINGAT: Waktunya menyiram " + nama + "!"
    else:
        teks = teks + "Pengingat: siram lagi " + str(siram - int(hari)) + " hari lagi"
    label_jadwal.config(text=teks)

def cek_checklist():
    selesai = v_siram.get() + v_pupuk.get() + v_daun.get()
    if selesai == 3:
        label_checklist.config(text="Semua kegiatan selesai. Hebat!")
    else:
        label_checklist.config(text="Selesai " + str(selesai) + " dari 3 kegiatan")

jendela = Tk()
jendela.title("PlantCare")
jendela.geometry("360x620")

Label(jendela, text="PLANTCARE", font=("Arial", 14, "bold")).pack(pady=10)

Label(jendela, text="Nama tanaman:").pack()
kolom_nama = Entry(jendela)
kolom_nama.pack()

Label(jendela, text="Jenis tanaman:").pack()
jenis = StringVar()
jenis.set("Tanaman hias")
OptionMenu(jendela, jenis, "Tanaman hias", "Sukulen", "Sayuran").pack()

Label(jendela, text="Terakhir disiram berapa hari yang lalu?").pack()
kolom_hari = Entry(jendela)
kolom_hari.pack()

Button(jendela, text="Lihat Jadwal", command=lihat_jadwal).pack(pady=8)

label_jadwal = Label(jendela, text="", justify=LEFT, font=("Arial", 10, "bold"))
label_jadwal.pack()

Label(jendela, text="Checklist hari ini:").pack(pady=8)
v_siram = IntVar()
v_pupuk = IntVar()
v_daun = IntVar()
Checkbutton(jendela, text="Menyiram", variable=v_siram).pack(anchor=W, padx=100)
Checkbutton(jendela, text="Memberi pupuk", variable=v_pupuk).pack(anchor=W, padx=100)
Checkbutton(jendela, text="Membersihkan daun", variable=v_daun).pack(anchor=W, padx=100)
Button(jendela, text="Cek Checklist", command=cek_checklist).pack(pady=5)

label_checklist = Label(jendela, text="")
label_checklist.pack()

jendela.mainloop()
