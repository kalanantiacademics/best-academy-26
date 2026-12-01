from tkinter import *

total = 0

def tambah():
    global total
    nama = kolom_nama.get()
    jumlah = kolom_jumlah.get()
    if nama == "" or jumlah.isdigit() == False:
        label_total.config(text="Isi nama dan jumlah (angka) dulu ya")
        return
    kg = int(jumlah) * pilihan.get()
    total = total + kg
    listbox.insert(END, nama + " : " + str(kg) + " kg")
    label_total.config(text="Total: " + str(total) + " kg")
    kolom_jumlah.delete(0, END)

def reset():
    global total
    total = 0
    listbox.delete(0, END)
    label_total.config(text="Total: 0 kg")

jendela = Tk()
jendela.title("Timbang Panen Kilat")
jendela.geometry("320x450")

Label(jendela, text="TIMBANG PANEN KILAT", font=("Arial", 14, "bold")).pack(pady=10)

Label(jendela, text="Nama panen:").pack()
kolom_nama = Entry(jendela)
kolom_nama.pack()

Label(jendela, text="Jumlah:").pack()
kolom_jumlah = Entry(jendela)
kolom_jumlah.pack()

Label(jendela, text="Pilih wadah:").pack(pady=5)
pilihan = IntVar()
pilihan.set(50)
Radiobutton(jendela, text="Karung (50 kg)", variable=pilihan, value=50).pack()
Radiobutton(jendela, text="Keranjang (20 kg)", variable=pilihan, value=20).pack()
Radiobutton(jendela, text="Kilogram", variable=pilihan, value=1).pack()

Button(jendela, text="Tambah", command=tambah).pack(pady=5)
Button(jendela, text="Reset", command=reset).pack()

listbox = Listbox(jendela, width=35)
listbox.pack(pady=10)

label_total = Label(jendela, text="Total: 0 kg", font=("Arial", 12, "bold"))
label_total.pack()

jendela.mainloop()
