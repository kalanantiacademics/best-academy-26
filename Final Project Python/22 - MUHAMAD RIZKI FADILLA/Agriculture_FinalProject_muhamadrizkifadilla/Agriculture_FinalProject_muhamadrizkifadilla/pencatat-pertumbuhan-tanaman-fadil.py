import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime, timedelta

class PlantReminderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Pengingat Pertumbuhan & Perawatan Tanaman")
        self.root.geometry("680x480")
        self.root.config(bg="#f0f4f1")

        # Penyimpanan data sementara (List dictionary)
        self.plants = []

        # Judul Aplikasi
        title_label = tk.Label(root, text="🌱 Pengingat Perawatan Tanaman", font=("Arial", 16, "bold"), bg="#f0f4f1", fg="#2e7d32")
        title_label.pack(pady=10)

        # Frame Form Input
        form_frame = tk.LabelFrame(root, text=" Tambah Tanaman Baru ", font=("Arial", 10, "bold"), bg="#f0f4f1", fg="#333", padx=10, pady=10)
        form_frame.pack(fill="x", padx=20, pady=5)

        tk.Label(form_frame, text="Nama Tanaman:", bg="#f0f4f1").grid(row=0, column=0, sticky="w", pady=2)
        self.entry_name = tk.Entry(form_frame, width=22)
        self.entry_name.grid(row=0, column=1, padx=5, pady=2)

        tk.Label(form_frame, text="Interval Siram (Hari):", bg="#f0f4f1").grid(row=0, column=2, sticky="w", pady=2)
        self.entry_interval = tk.Entry(form_frame, width=8)
        self.entry_interval.grid(row=0, column=3, padx=5, pady=2)
        self.entry_interval.insert(0, "3")

        tk.Label(form_frame, text="Catatan / Tips:", bg="#f0f4f1").grid(row=1, column=0, sticky="w", pady=2)
        self.entry_notes = tk.Entry(form_frame, width=35)
        self.entry_notes.grid(row=1, column=1, columnspan=3, sticky="we", padx=5, pady=2)

        btn_add = tk.Button(form_frame, text="Tambah Tanaman", bg="#4caf50", fg="white", font=("Arial", 9, "bold"), command=self.add_plant)
        btn_add.grid(row=0, column=4, rowspan=2, padx=10, sticky="ns")

        # Frame Daftar Tanaman (Tabel)
        list_frame = tk.Frame(root, bg="#f0f4f1")
        list_frame.pack(fill="both", expand=True, padx=20, pady=10)

        columns = ("Nama", "Interval", "Terakhir Disiram", "Siram Berikutnya", "Catatan")
        self.tree = ttk.Treeview(list_frame, columns=columns, show="headings", height=8)
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=115, anchor="center")
        self.tree.column("Catatan", width=140)

        scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Frame Tombol Aksi
        action_frame = tk.Frame(root, bg="#f0f4f1")
        action_frame.pack(fill="x", padx=20, pady=5)

        btn_water = tk.Button(action_frame, text="💧 Siram Tanaman (Reset Jadwal)", bg="#2196f3", fg="white", font=("Arial", 9, "bold"), command=self.water_plant)
        btn_water.pack(side="left", padx=5)

        btn_delete = tk.Button(action_frame, text="🗑️ Hapus Tanaman", bg="#f44336", fg="white", font=("Arial", 9, "bold"), command=self.delete_plant)
        btn_delete.pack(side="left", padx=5)

        # Muat contoh data awal
        self.load_sample_data()
        self.update_table()

    def load_sample_data(self):
        today = datetime.now().date()
        self.plants.append({
            "name": "Monstera Deliciosa",
            "interval": 5,
            "last_watered": today - timedelta(days=4),
            "next_water": today - timedelta(days=4) + timedelta(days=5),
            "notes": "Letakkan di tempat teduh"
        })
        self.plants.append({
            "name": "Kaktus Mini",
            "interval": 14,
            "last_watered": today - timedelta(days=12),
            "next_water": today - timedelta(days=12) + timedelta(days=14),
            "notes": "Jangan terlalu sering disiram"
        })

    def add_plant(self):
        name = self.entry_name.get().strip()
        interval_str = self.entry_interval.get().strip()
        notes = self.entry_notes.get().strip()

        if not name:
            messagebox.showerror("Error", "Nama tanaman tidak boleh kosong!")
            return

        try:
            interval = int(interval_str)
            if interval <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Interval harus berupa angka hari yang valid (> 0)!")
            return

        today = datetime.now().date()
        next_water = today + timedelta(days=interval)

        plant = {
            "name": name,
            "interval": interval,
            "last_watered": today,
            "next_water": next_water,
            "notes": notes if notes else "-"
        }

        self.plants.append(plant)
        self.update_table()
        
        # Bersihkan input form
        self.entry_name.delete(0, tk.END)
        self.entry_interval.delete(0, tk.END)
        self.entry_interval.insert(0, "3")
        self.entry_notes.delete(0, tk.END)
        messagebox.showinfo("Sukses", f"Tanaman '{name}' berhasil ditambahkan!")

    def update_table(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        for idx, p in enumerate(self.plants):
            self.tree.insert("", "end", iid=idx, values=(
                p["name"],
                f"{p['interval']} hari",
                p["last_watered"].strftime("%Y-%m-%d"),
                p["next_water"].strftime("%Y-%m-%d"),
                p["notes"]
            ))

    def water_plant(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Peringatan", "Pilih baris tanaman yang ingin disiram terlebih dahulu!")
            return

        idx = int(selected_item[0])
        today = datetime.now().date()
        
        self.plants[idx]["last_watered"] = today
        self.plants[idx]["next_water"] = today + timedelta(days=self.plants[idx]["interval"])
        
        self.update_table()
        messagebox.showinfo("Berhasil", f"Tanaman '{self.plants[idx]['name']}' telah disiram! Jadwal diperbarui.")

    def delete_plant(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Peringatan", "Pilih baris tanaman yang ingin dihapus terlebih dahulu!")
            return

        idx = int(selected_item[0])
        plant_name = self.plants[idx]["name"]
        
        if messagebox.askyesno("Konfirmasi", f"Yakin ingin menghapus '{plant_name}'?"):
            del self.plants[idx]
            self.update_table()
            messagebox.showinfo("Berhasil", f"Tanaman '{plant_name}' berhasil dihapus.")

if __name__ == "__main__":
    root = tk.Tk()
    app = PlantReminderApp(root)
    root.mainloop()