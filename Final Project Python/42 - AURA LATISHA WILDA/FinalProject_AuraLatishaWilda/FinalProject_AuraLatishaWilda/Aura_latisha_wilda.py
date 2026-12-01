from tkinter import *

total = 0

def tambah():
    global total
    berat = kolom_berat.get()
    harga = kolom_harga.get()
    if berat.isdigit() == False or harga.isdigit() == False:
        label_total.config(text="Isi berat dan harga dengan angka ya")
        return
    pendapatan = int(berat) * int(harga)
    total = total + pendapatan
    listbox.insert(END, jenis.get() + ": " + berat + " kg x Rp" + harga + " = Rp" + str(pendapatan))
    label_total.config(text="Total pendapatan: Rp" + str(total))
    kolom_berat.delete(0, END)
    kolom_harga.delete(0, END)

def reset():
    global total
    total = 0
    listbox.delete(0, END)
    label_total.config(text="Total pendapatan: Rp0")

jendela = Tk()
jendela.title("Jual Panen")
jendela.geometry("380x470")

Label(jendela, text="JUAL PANEN", font=("Arial", 14, "bold")).pack(pady=10)

Label(jendela, text="Jenis hasil panen:").pack()
jenis = StringVar()
jenis.set("Jagung")
OptionMenu(jendela, jenis, "Jagung", "Padi", "Cabai", "Tomat").pack()

Label(jendela, text="Berat yang dijual (kg):").pack()
kolom_berat = Entry(jendela)
kolom_berat.pack()

Label(jendela, text="Harga per kg (Rp):").pack()
kolom_harga = Entry(jendela)
kolom_harga.pack()

Button(jendela, text="Tambah Penjualan", command=tambah).pack(pady=5)
Button(jendela, text="Reset", command=reset).pack()

Label(jendela, text="Ringkasan penjualan:").pack(pady=5)
listbox = Listbox(jendela, width=45)
listbox.pack()

label_total = Label(jendela, text="Total pendapatan: Rp0", font=("Arial", 12, "bold"))
label_total.pack(pady=10)

jendela.mainloop()
