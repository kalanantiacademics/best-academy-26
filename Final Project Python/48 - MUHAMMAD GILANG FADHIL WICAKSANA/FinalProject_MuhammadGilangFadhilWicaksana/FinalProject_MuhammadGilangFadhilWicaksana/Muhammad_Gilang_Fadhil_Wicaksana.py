import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("HARVESTLY - Crop Yield & Revenue Tracker")
root.geometry("700x500")
root.configure(bg="#F5F0E6")

harvests = []

# TITLE
tk.Label(root, text="🌾 HARVESTLY", font=("Arial", 22, "bold"),
         bg="#8B5A2B", fg="white", pady=10).pack(fill="x")

tk.Label(root, text="Crop Yield & Revenue Tracker",
         bg="#F5F0E6", fg="#8B5A2B").pack(pady=5)

# FORM
form = tk.Frame(root, bg="#F5F0E6")
form.pack(pady=10)

tk.Label(form, text="Crop Name:", bg="#F5F0E6").grid(row=0, column=0)
name = tk.Entry(form, width=20)
name.grid(row=0, column=1, padx=5)

tk.Label(form, text="Harvest (kg):", bg="#F5F0E6").grid(row=1, column=0)
weight = tk.Entry(form, width=20)
weight.grid(row=1, column=1, padx=5, pady=5)

tk.Label(form, text="Price per kg (Rp):", bg="#F5F0E6").grid(row=2, column=0)
price = tk.Entry(form, width=20)
price.grid(row=2, column=1, padx=5)

# TABLE
table = ttk.Treeview(root, columns=("name", "weight", "price", "revenue"),
                     show="headings", height=8)

for col, title in zip(("name", "weight", "price", "revenue"),
                      ("Crop Name", "Harvest (kg)", "Price/kg", "Revenue (Rp)")):
    table.heading(col, text=title)

table.pack(padx=15, pady=10, fill="both", expand=True)

# TOTAL REVENUE
total_label = tk.Label(root, text="Total Revenue: Rp 0",
                       font=("Arial", 12, "bold"),
                       bg="#F5F0E6", fg="#246B45")
total_label.pack(pady=5)

# ADD HARVEST
def tambah():
    try:
        kg = float(weight.get())
        harga = int(price.get())

        if not name.get() or kg <= 0 or harga <= 0:
            raise ValueError

        pendapatan = kg * harga
        data = [name.get(), kg, harga, pendapatan]
        harvests.append(data)

        table.insert("", "end", values=(
            name.get(), kg, harga, f"{pendapatan:,.0f}"
        ))

        total = sum(item[3] for item in harvests)
        total_label.config(text=f"Total Revenue: Rp {total:,.0f}")

        name.delete(0, "end")
        weight.delete(0, "end")
        price.delete(0, "end")

    except ValueError:
        messagebox.showwarning("Warning", "Please enter valid data!")

# DELETE HARVEST
def hapus():
    selected = table.selection()

    if selected:
        index = table.index(selected[0])
        table.delete(selected[0])
        harvests.pop(index)

        total = sum(item[3] for item in harvests)
        total_label.config(text=f"Total Revenue: Rp {total:,.0f}")
    else:
        messagebox.showwarning("Warning", "Select a harvest first!")

# BUTTONS
buttons = tk.Frame(root, bg="#F5F0E6")
buttons.pack(pady=10)

tk.Button(buttons, text="Add Harvest", command=tambah,
          bg="#8B5A2B", fg="white", width=15).pack(side="left", padx=5)

tk.Button(buttons, text="Delete", command=hapus,
          bg="#C94C4C", fg="white", width=15).pack(side="left", padx=5)

root.mainloop()
