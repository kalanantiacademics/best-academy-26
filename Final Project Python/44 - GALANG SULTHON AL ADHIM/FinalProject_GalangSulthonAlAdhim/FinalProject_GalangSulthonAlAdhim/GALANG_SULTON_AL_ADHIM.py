import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("GROWSTOCK - Digital Gardening Inventory")
root.geometry("700x500")
root.configure(bg="#EAF5EC")

inventory = []

# TITLE
tk.Label(root, text="🌿 GROWSTOCK", font=("Arial", 22, "bold"),
         bg="#246B45", fg="white", pady=10).pack(fill="x")

tk.Label(root, text="Digital Gardening Inventory",
         bg="#EAF5EC", fg="#246B45").pack(pady=5)

# FORM
form = tk.Frame(root, bg="#EAF5EC")
form.pack(pady=10)

tk.Label(form, text="Item Name:", bg="#EAF5EC").grid(row=0, column=0)
name = tk.Entry(form, width=20)
name.grid(row=0, column=1, padx=5)

tk.Label(form, text="Category:", bg="#EAF5EC").grid(row=1, column=0)
category = ttk.Combobox(form, values=["Fertilizer", "Seeds", "Tools", "Vitamin"],
                        width=17, state="readonly")
category.grid(row=1, column=1, padx=5, pady=5)

tk.Label(form, text="Stock:", bg="#EAF5EC").grid(row=2, column=0)
stock = tk.Entry(form, width=20)
stock.grid(row=2, column=1, padx=5)

tk.Label(form, text="Minimum Stock:", bg="#EAF5EC").grid(row=3, column=0)
minimum = tk.Entry(form, width=20)
minimum.grid(row=3, column=1, padx=5, pady=5)

# TABLE
table = ttk.Treeview(root, columns=("name", "category", "stock", "status"),
                     show="headings", height=8)

for col, title in zip(("name", "category", "stock", "status"),
                      ("Item Name", "Category", "Stock", "Status")):
    table.heading(col, text=title)

table.pack(padx=15, pady=10, fill="both", expand=True)

# REFRESH TABLE
def refresh():
    for item in table.get_children():
        table.delete(item)

    for item in inventory:
        status = "Low Stock" if item[2] <= item[3] else "Available"
        table.insert("", "end", values=(item[0], item[1], item[2], status))

# ADD ITEM
def tambah():
    try:
        jumlah = int(stock.get())
        batas = int(minimum.get())

        if not name.get() or not category.get() or jumlah < 0 or batas < 0:
            raise ValueError

        inventory.append([name.get(), category.get(), jumlah, batas])
        refresh()

        name.delete(0, "end")
        stock.delete(0, "end")
        minimum.delete(0, "end")
        category.set("")

    except ValueError:
        messagebox.showwarning("Warning", "Please enter valid data!")

# STOCK IN
def masuk():
    selected = table.selection()
    if selected:
        index = table.index(selected[0])
        inventory[index][2] += 1
        refresh()
    else:
        messagebox.showwarning("Warning", "Select an item first!")

# STOCK OUT
def keluar():
    selected = table.selection()
    if selected:
        index = table.index(selected[0])

        if inventory[index][2] > 0:
            inventory[index][2] -= 1
            refresh()
        else:
            messagebox.showwarning("Warning", "Stock is empty!")
    else:
        messagebox.showwarning("Warning", "Select an item first!")

# DELETE ITEM
def hapus():
    selected = table.selection()
    if selected:
        index = table.index(selected[0])
        inventory.pop(index)
        refresh()
    else:
        messagebox.showwarning("Warning", "Select an item first!")

# BUTTONS
buttons = tk.Frame(root, bg="#EAF5EC")
buttons.pack(pady=10)

tk.Button(buttons, text="Add Item", command=tambah,
          bg="#246B45", fg="white", width=12).pack(side="left", padx=4)

tk.Button(buttons, text="Stock In (+1)", command=masuk,
          bg="#2980B9", fg="white", width=12).pack(side="left", padx=4)

tk.Button(buttons, text="Stock Out (-1)", command=keluar,
          bg="#D18B25", fg="white", width=12).pack(side="left", padx=4)

tk.Button(buttons, text="Delete", command=hapus,
          bg="#C94C4C", fg="white", width=12).pack(side="left", padx=4)

root.mainloop()
