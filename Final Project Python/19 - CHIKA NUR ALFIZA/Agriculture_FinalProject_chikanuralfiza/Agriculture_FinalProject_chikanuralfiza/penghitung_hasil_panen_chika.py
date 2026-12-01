
import tkinter as tk
from tkinter import ttk, messagebox


def add_data():
    name = entry_name.get().strip()

    if not name:
        messagebox.showerror("Error", "Nama tanaman tidak boleh kosong!")
        return

    try:
        harvest_kg = float(entry_harvest.get())
        price = float(entry_price.get())

        if harvest_kg < 0 or price < 0:
            messagebox.showerror(
                "Error",
                "Harvest dan price tidak boleh negatif!"
            )
            return

        total = harvest_kg * price

        data = {
            "name": name,
            "harvest": harvest_kg,
            "price": price,
            "total": total
        }

        records.append(data)

        messagebox.showinfo(
            "Success",
            f"Data berhasil ditambahkan!\n\n"
            f"Tanaman: {name}\n"
            f"Hasil panen: {harvest_kg} kg\n"
            f"Harga per kg: Rp{price:,.2f}\n"
            f"Total pendapatan: Rp{total:,.2f}"
        )

        entry_name.delete(0, tk.END)
        entry_harvest.delete(0, tk.END)
        entry_price.delete(0, tk.END)

        show_data()

    except ValueError:
        messagebox.showerror(
            "Error",
            "Harvest dan price harus berupa angka!"
        )


def show_data():
    for item in tree.get_children():
        tree.delete(item)

    grand_total = 0

    for index, item in enumerate(records, 1):
        tree.insert(
            "",
            tk.END,
            values=(
                index,
                item["name"],
                item["harvest"],
                f"Rp{item['price']:,.2f}",
                f"Rp{item['total']:,.2f}"
            )
        )

        grand_total += item["total"]

    label_total.config(
        text=f"TOTAL PENDAPATAN: Rp{grand_total:,.2f}"
    )


def exit_app():
    if messagebox.askyesno("Exit", "Yakin ingin keluar?"):
        root.destroy()


# Menyimpan data
records = []


# Membuat window utama
root = tk.Tk()
root.title("aplikasi pertanian")
root.geometry("850x600")
root.configure(bg="#EAF4EA")
root.resizable(False, False)


# Judul aplikasi
title = tk.Label(
    root,
    text="PENGHITUNG JUMLAH HASIL PANEN",
    font=("Arial", 22, "bold"),
    bg="#2E7D32",
    fg="white",
    pady=15
)
title.pack(fill="x")


# Frame input
input_frame = tk.LabelFrame(
    root,
    text="Input Data Tanaman",
    font=("Arial", 12, "bold"),
    bg="#EAF4EA",
    padx=20,
    pady=15
)
input_frame.pack(fill="x", padx=20, pady=15)


# Nama tanaman
tk.Label(
    input_frame,
    text="Nama Tanaman:",
    bg="#EAF4EA",
    font=("Arial", 11)
).grid(row=0, column=0, sticky="w", pady=8)

entry_name = tk.Entry(input_frame, width=35, font=("Arial", 11))
entry_name.grid(row=0, column=1, padx=10)


# Harvest
tk.Label(
    input_frame,
    text="Harvest (kg):",
    bg="#EAF4EA",
    font=("Arial", 11)
).grid(row=1, column=0, sticky="w", pady=8)

entry_harvest = tk.Entry(input_frame, width=35, font=("Arial", 11))
entry_harvest.grid(row=1, column=1, padx=10)


# Price
tk.Label(
    input_frame,
    text="Price / kg (Rp):",
    bg="#EAF4EA",
    font=("Arial", 11)
).grid(row=2, column=0, sticky="w", pady=8)

entry_price = tk.Entry(input_frame, width=35, font=("Arial", 11))
entry_price.grid(row=2, column=1, padx=10)


# Tombol
button_frame = tk.Frame(input_frame, bg="#EAF4EA")
button_frame.grid(row=3, column=0, columnspan=2, pady=15)

tk.Button(
    button_frame,
    text="Add Data",
    command=add_data,
    bg="#2E7D32",
    fg="white",
    font=("Arial", 10, "bold"),
    width=15
).pack(side="left", padx=5)

tk.Button(
    button_frame,
    text="Show Data",
    command=show_data,
    bg="#1976D2",
    fg="white",
    font=("Arial", 10, "bold"),
    width=15
).pack(side="left", padx=5)

tk.Button(
    button_frame,
    text="Exit",
    command=exit_app,
    bg="#C62828",
    fg="white",
    font=("Arial", 10, "bold"),
    width=15
).pack(side="left", padx=5)


# Frame tabel
table_frame = tk.LabelFrame(
    root,
    text="Harvest Data",
    font=("Arial", 12, "bold"),
    bg="#EAF4EA",
    padx=10,
    pady=10
)
table_frame.pack(fill="both", expand=True, padx=20, pady=10)


# Membuat tabel
columns = ("No", "Nama Tanaman", "Harvest (kg)", "Price / kg", "Total")

tree = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    height=10
)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, anchor="center", width=150)

tree.column("No", width=50)

tree.pack(fill="both", expand=True)


# Total pendapatan
label_total = tk.Label(
    root,
    text="TOTAL PENDAPATAN: Rp0.00",
    font=("Arial", 15, "bold"),
    bg="#2E7D32",
    fg="white",
    pady=12
)
label_total.pack(fill="x", padx=20, pady=10)


# Menjalankan aplikasi
root.mainloop()

