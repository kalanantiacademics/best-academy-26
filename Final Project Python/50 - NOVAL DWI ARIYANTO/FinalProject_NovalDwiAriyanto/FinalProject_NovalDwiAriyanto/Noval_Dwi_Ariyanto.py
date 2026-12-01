import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date

root = tk.Tk()
root.title("PLANTIVA - Smart Plant Care System")
root.geometry("700x500")
root.configure(bg="#EAF5EC")

plants = []

# TITLE
tk.Label(
    root, text="🌱 PLANTIVA",
    font=("Arial", 22, "bold"),
    bg="#246B45", fg="white",
    pady=10
).pack(fill="x")

tk.Label(
    root, text="Smart Plant Care System",
    font=("Arial", 11),
    bg="#EAF5EC", fg="#246B45"
).pack(pady=5)

# FORM
form = tk.Frame(root, bg="#EAF5EC")
form.pack(pady=10)

tk.Label(form, text="Plant Name:", bg="#EAF5EC").grid(row=0, column=0)
name = tk.Entry(form, width=20)
name.grid(row=0, column=1, padx=5)

tk.Label(form, text="Plant Type:", bg="#EAF5EC").grid(row=1, column=0)
jenis = ttk.Combobox(
    form, values=["Flower", "Vegetable", "Fruit"],
    width=17, state="readonly"
)
jenis.grid(row=1, column=1, padx=5, pady=5)

tk.Label(form, text="Watering Date:", bg="#EAF5EC").grid(row=2, column=0)
tanggal = tk.Entry(form, width=20)
tanggal.grid(row=2, column=1, padx=5)

tk.Label(form, text="Condition:", bg="#EAF5EC").grid(row=3, column=0)
kondisi = ttk.Combobox(
    form, values=["Healthy", "Wilting", "Sick"],
    width=17, state="readonly"
)
kondisi.grid(row=3, column=1, padx=5, pady=5)

# TABLE
table = ttk.Treeview(
    root,
    columns=("name", "type", "date", "condition"),
    show="headings",
    height=8
)

for col, title in zip(
    ("name", "type", "date", "condition"),
    ("Plant Name", "Type", "Watering Date", "Condition")
):
    table.heading(col, text=title)

table.pack(padx=15, pady=10, fill="both", expand=True)

# ADD PLANT
def tambah():
    if not name.get() or not jenis.get() or not tanggal.get() or not kondisi.get():
        messagebox.showwarning("Warning", "Please complete all fields!")
        return

    try:
        date.fromisoformat(tanggal.get())
    except ValueError:
        messagebox.showerror("Error", "Use YYYY-MM-DD date format!")
        return

    data = (name.get(), jenis.get(), tanggal.get(), kondisi.get())
    plants.append(data)
    table.insert("", "end", values=data)

    name.delete(0, "end")
    tanggal.delete(0, "end")
    jenis.set("")
    kondisi.set("")

# DELETE PLANT
def hapus():
    selected = table.selection()

    if selected:
        index = table.index(selected[0])
        table.delete(selected[0])
        plants.pop(index)
    else:
        messagebox.showwarning("Warning", "Select a plant first!")

# REMINDER
def reminder():
    today = date.today().isoformat()
    due = [p[0] for p in plants if p[2] <= today]

    if due:
        messagebox.showinfo("Reminder", "Water your plants:\n" + "\n".join(due))
    else:
        messagebox.showinfo("Reminder", "No watering schedule due!")

# BUTTONS
buttons = tk.Frame(root, bg="#EAF5EC")
buttons.pack(pady=10)

tk.Button(buttons, text="Add Plant", command=tambah,
          bg="#246B45", fg="white", width=12).pack(side="left", padx=5)

tk.Button(buttons, text="Delete Plant", command=hapus,
          bg="#C94C4C", fg="white", width=12).pack(side="left", padx=5)

tk.Button(buttons, text="Care Reminder", command=reminder,
          bg="#D18B25", fg="white", width=12).pack(side="left", padx=5)

root.mainloop()
