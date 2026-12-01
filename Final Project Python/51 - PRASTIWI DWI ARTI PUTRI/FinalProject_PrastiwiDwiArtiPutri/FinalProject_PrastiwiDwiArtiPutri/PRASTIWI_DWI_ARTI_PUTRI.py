from tkinter import *

def periksa():
    kuning = v_kuning.get()
    kering = v_kering.get()
    layu = v_layu.get()
    gelap = v_gelap.get()

    if kering == 1 and (kuning == 1 or layu == 1):
        masalah = "Tanaman kemungkinan kekurangan air."
        saran = "Periksa kelembapan tanah dan lakukan penyiraman secukupnya."
    elif kuning == 1 and gelap == 1:
        masalah = "Tanaman kemungkinan kurang cahaya."
        saran = "Pindahkan tanaman ke tempat yang lebih terang."
    elif kuning == 1:
        masalah = "Tanaman kemungkinan kelebihan air atau kurang nutrisi."
        saran = "Kurangi penyiraman dan coba beri pupuk."
    elif layu == 1:
        masalah = "Akar atau suhu sekitar tanaman mungkin bermasalah."
        saran = "Periksa akar dan jauhkan tanaman dari panas berlebih."
    elif kering == 1:
        masalah = "Tanah mulai kering."
        saran = "Siram tanaman secukupnya."
    elif gelap == 1:
        masalah = "Tanaman kurang mendapat cahaya."
        saran = "Pindahkan tanaman ke tempat yang lebih terang."
    else:
        masalah = "Tanaman tampak sehat."
        saran = "Lanjutkan perawatan seperti biasa."

    label_hasil.config(text="Hasil pemeriksaan:\n" + masalah + "\nSaran: " + saran)

def buat_pertanyaan(teks, variabel):
    Label(jendela, text=teks).pack(pady=3)
    Radiobutton(jendela, text="Ya", variable=variabel, value=1).pack()
    Radiobutton(jendela, text="Tidak", variable=variabel, value=0).pack()

jendela = Tk()
jendela.title("GreenCheck")
jendela.geometry("360x650")

Label(jendela, text="GREENCHECK", font=("Arial", 14, "bold")).pack(pady=10)

v_kuning = IntVar()
v_kering = IntVar()
v_layu = IntVar()
v_gelap = IntVar()

buat_pertanyaan("Daun menguning?", v_kuning)
buat_pertanyaan("Tanah kering?", v_kering)
buat_pertanyaan("Daun layu?", v_layu)
buat_pertanyaan("Tanaman kurang cahaya?", v_gelap)

Button(jendela, text="Periksa", command=periksa).pack(pady=8)

label_hasil = Label(jendela, text="", wraplength=320, font=("Arial", 10, "bold"))
label_hasil.pack()

jendela.mainloop()
