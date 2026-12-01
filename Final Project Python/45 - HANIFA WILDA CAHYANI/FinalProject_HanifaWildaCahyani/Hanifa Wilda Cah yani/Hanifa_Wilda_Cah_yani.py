from tkinter import *

def periksa():
    kuning = v_kuning.get()
    layu = v_layu.get()
    bercak = v_bercak.get()
    lambat = v_lambat.get()
    kering = v_kering.get()
    gelap = v_gelap.get()

    if kuning + layu + bercak + lambat + kering + gelap == 0:
        label_hasil.config(text="Pilih gejala dulu ya")
        return

    if layu == 1 and kering == 1:
        masalah = "Tanaman kekurangan air."
        saran = "Periksa kelembapan tanah dan siram tanaman secukupnya."
    elif kuning == 1 and gelap == 1:
        masalah = "Tanaman kurang cahaya sehingga daun menguning."
        saran = "Pindahkan tanaman ke tempat yang lebih terang."
    elif bercak == 1:
        masalah = "Tanaman mungkin terkena jamur atau hama."
        saran = "Buang daun yang berbercak dan jangan menyiram daunnya."
    elif lambat == 1 and gelap == 1:
        masalah = "Tanaman kurang cahaya sehingga tumbuh lambat."
        saran = "Letakkan tanaman di tempat yang terkena matahari."
    elif kuning == 1:
        masalah = "Tanaman kelebihan air atau kurang nutrisi."
        saran = "Kurangi penyiraman dan beri pupuk secukupnya."
    elif lambat == 1:
        masalah = "Tanaman kurang nutrisi."
        saran = "Beri pupuk dan periksa ukuran pot."
    elif layu == 1:
        masalah = "Tanaman kepanasan atau akarnya bermasalah."
        saran = "Pindahkan ke tempat teduh dan periksa akarnya."
    elif kering == 1:
        masalah = "Tanah terlalu kering."
        saran = "Siram tanaman secukupnya."
    else:
        masalah = "Tanaman kurang cahaya."
        saran = "Pindahkan tanaman ke tempat yang lebih terang."

    label_hasil.config(text="Kemungkinan masalah:\n" + masalah + "\n\nSaran:\n" + saran)

def reset():
    v_kuning.set(0)
    v_layu.set(0)
    v_bercak.set(0)
    v_lambat.set(0)
    v_kering.set(0)
    v_gelap.set(0)
    label_hasil.config(text="")

jendela = Tk()
jendela.title("Plant Doctor")
jendela.geometry("360x520")

Label(jendela, text="PLANT DOCTOR", font=("Arial", 14, "bold")).pack(pady=10)
Label(jendela, text="Centang gejala yang terlihat:").pack()

v_kuning = IntVar()
v_layu = IntVar()
v_bercak = IntVar()
v_lambat = IntVar()
v_kering = IntVar()
v_gelap = IntVar()

Checkbutton(jendela, text="Daun menguning", variable=v_kuning).pack(anchor=W, padx=60)
Checkbutton(jendela, text="Daun layu", variable=v_layu).pack(anchor=W, padx=60)
Checkbutton(jendela, text="Daun berbercak", variable=v_bercak).pack(anchor=W, padx=60)
Checkbutton(jendela, text="Pertumbuhan lambat", variable=v_lambat).pack(anchor=W, padx=60)
Checkbutton(jendela, text="Tanah terlalu kering", variable=v_kering).pack(anchor=W, padx=60)
Checkbutton(jendela, text="Tanaman kurang cahaya", variable=v_gelap).pack(anchor=W, padx=60)

Button(jendela, text="Periksa", command=periksa).pack(pady=8)
Button(jendela, text="Reset", command=reset).pack()

label_hasil = Label(jendela, text="", wraplength=320, font=("Arial", 10, "bold"))
label_hasil.pack(pady=10)

jendela.mainloop()
