from tkinter import *

def periksa():
    warna = warna_daun.get()
    tanah = kondisi_tanah.get()
    cahaya = cahaya_tanaman.get()
    daun = kondisi_daun.get()

    if tanah == "Kering" and (daun == "Layu" or warna == "Menguning"):
        masalah = "Tanaman kemungkinan kekurangan air."
        saran = "Periksa kelembapan tanah dan lakukan penyiraman secukupnya."
    elif tanah == "Terlalu basah" and (warna == "Menguning" or daun == "Layu"):
        masalah = "Tanaman kemungkinan kelebihan air."
        saran = "Kurangi penyiraman dan pastikan pot punya lubang air."
    elif cahaya == "Kurang" and warna == "Menguning":
        masalah = "Tanaman kemungkinan kurang cahaya."
        saran = "Pindahkan tanaman ke tempat yang lebih terang."
    elif cahaya == "Terlalu terik" and (daun == "Layu" or warna == "Berbercak coklat"):
        masalah = "Tanaman kemungkinan kepanasan."
        saran = "Pindahkan tanaman ke tempat teduh."
    elif warna == "Berbercak coklat":
        masalah = "Tanaman kemungkinan terkena jamur atau hama."
        saran = "Buang daun yang berbercak dan periksa tanaman setiap hari."
    else:
        masalah = "Tanaman tampak sehat."
        saran = "Lanjutkan perawatan seperti biasa."

    label_hasil.config(text="Hasil pemeriksaan:\n" + masalah + "\nSaran: " + saran)

jendela = Tk()
jendela.title("GreenCheck")
jendela.geometry("360x500")

Label(jendela, text="GREENCHECK", font=("Arial", 14, "bold")).pack(pady=10)

Label(jendela, text="Warna daun:").pack()
warna_daun = StringVar()
warna_daun.set("Hijau segar")
OptionMenu(jendela, warna_daun, "Hijau segar", "Menguning", "Berbercak coklat").pack()

Label(jendela, text="Kondisi tanah:").pack(pady=5)
kondisi_tanah = StringVar()
kondisi_tanah.set("Lembap")
OptionMenu(jendela, kondisi_tanah, "Lembap", "Kering", "Terlalu basah").pack()

Label(jendela, text="Pencahayaan:").pack(pady=5)
cahaya_tanaman = StringVar()
cahaya_tanaman.set("Cukup")
OptionMenu(jendela, cahaya_tanaman, "Cukup", "Kurang", "Terlalu terik").pack()

Label(jendela, text="Kondisi daun:").pack(pady=5)
kondisi_daun = StringVar()
kondisi_daun.set("Segar")
OptionMenu(jendela, kondisi_daun, "Segar", "Layu").pack()

Button(jendela, text="Periksa", command=periksa).pack(pady=12)

label_hasil = Label(jendela, text="", wraplength=320, font=("Arial", 10, "bold"))
label_hasil.pack()

jendela.mainloop()
