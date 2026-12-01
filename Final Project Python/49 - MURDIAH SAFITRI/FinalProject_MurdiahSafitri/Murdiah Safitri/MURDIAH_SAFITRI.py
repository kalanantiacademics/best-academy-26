from tkinter import *

grade_a = 0
grade_b = 0
grade_c = 0

def hitung():
    global grade_a, grade_b, grade_c
    nama = kolom_nama.get()
    jumlah = kolom_jumlah.get()
    if nama == "" or jumlah.isdigit() == False:
        label_hasil.config(text="Isi nama dan jumlah (angka) dulu ya")
        return
    jumlah = int(jumlah)

    if pilihan.get() == "Grade A (bagus)":
        grade_a = grade_a + jumlah
    elif pilihan.get() == "Grade B (sedang)":
        grade_b = grade_b + jumlah
    else:
        grade_c = grade_c + jumlah

    total = grade_a + grade_b + grade_c
    persen_a = grade_a / total * 100
    persen_b = grade_b / total * 100
    persen_c = grade_c / total * 100

    if persen_a >= 60:
        kesimpulan = "Kualitas panen BAGUS"
    elif persen_c >= 40:
        kesimpulan = "Kualitas panen KURANG BAGUS"
    else:
        kesimpulan = "Kualitas panen SEDANG"

    teks = "Hasil panen: " + nama + "\n"
    teks = teks + "Grade A: " + str(grade_a) + " kg (" + str(round(persen_a)) + "%)\n"
    teks = teks + "Grade B: " + str(grade_b) + " kg (" + str(round(persen_b)) + "%)\n"
    teks = teks + "Grade C: " + str(grade_c) + " kg (" + str(round(persen_c)) + "%)\n"
    teks = teks + "Total: " + str(total) + " kg\n\n"
    teks = teks + "Kesimpulan: " + kesimpulan
    label_hasil.config(text=teks)
    kolom_jumlah.delete(0, END)

def reset():
    global grade_a, grade_b, grade_c
    grade_a = 0
    grade_b = 0
    grade_c = 0
    label_hasil.config(text="")

jendela = Tk()
jendela.title("Kualitas Hasil Panen")
jendela.geometry("360x480")

Label(jendela, text="KUALITAS HASIL PANEN", font=("Arial", 14, "bold")).pack(pady=10)

Label(jendela, text="Nama hasil panen:").pack()
kolom_nama = Entry(jendela)
kolom_nama.pack()

Label(jendela, text="Jumlah (kg):").pack()
kolom_jumlah = Entry(jendela)
kolom_jumlah.pack()

Label(jendela, text="Kualitas:").pack()
pilihan = StringVar()
pilihan.set("Grade A (bagus)")
OptionMenu(jendela, pilihan, "Grade A (bagus)", "Grade B (sedang)", "Grade C (kurang bagus)").pack()

Button(jendela, text="Tambah & Hitung", command=hitung).pack(pady=8)
Button(jendela, text="Reset", command=reset).pack()

label_hasil = Label(jendela, text="", justify=LEFT, font=("Arial", 10, "bold"))
label_hasil.pack(pady=10)

jendela.mainloop()
