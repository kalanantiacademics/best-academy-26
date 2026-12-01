import tkinter as tk
from tkinter import messagebox, ttk

class AplikasiPanenTani:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Manajemen Hasil Panen")
        self.root.geometry("650x500")
        self.root.config(bg="#f0f4f1")

        # --- Judul Aplikasi ---
        title_label = tk.Label(
            root, text="🌱 Pencatatan & Manajemen Hasil Panen", 
            font=("Arial", 16, "bold"), bg="#f0f4f1", fg="#2e7d32"
        )
        title_label.pack(pady=10)

        # --- Frame Form Input ---
        form_frame = tk.LabelFrame(root, text=" Input Data Panen Baru ", font=("Arial", 10, "bold"), bg="#f0f4f1", fg="#333", padx=15, pady=15)
        form_frame.pack(fill="x", padx=20, pady=5)

        # 1. Nama Tanaman
        tk.Label(form_frame, text="Nama Tanaman:", bg="#f0f4f1").grid(row=0, column=0, sticky="w", pady=5)
        self.entry_tanaman = tk.Entry(form_frame, width=25)
        self.entry_tanaman.grid(row=0, column=1, padx=10, pady=5)

        # 2. Jumlah / Berat
        tk.Label(form_frame, text="Jumlah (Kg):", bg="#f0f4f1").grid(row=1, column=0, sticky="w", pady=5)
        self.entry_jumlah = tk.Entry(form_frame, width=25)
        self.entry_jumlah.grid(row=1, column=1, padx=10, pady=5)

        # 3. Tanggal Panen
        tk.Label(form_frame, text="Tanggal (DD-MM-YYYY):", bg="#f0f4f1").grid(row=2, column=0, sticky="w", pady=5)
        self.entry_tanggal = tk.Entry(form_frame, width=25)
        self.entry_tanggal.grid(row=2, column=1, padx=10, pady=5)

        # 4. Lokasi Lahan
        tk.Label(form_frame, text="Lokasi Lahan:", bg="#f0f4f1").grid(row=3, column=0, sticky="w", pady=5)
        self.entry_lokasi = tk.Entry(form_frame, width=25)
        self.entry_lokasi.grid(row=3, column=1, padx=10, pady=5)

        # Tombol Simpan
        btn_simpan = tk.Button(form_frame, text="Simpan Data", bg="#4caf50", fg="white", font=("Arial", 10, "bold"), command=self.tambah_data)
        btn_simpan.grid(row=4, column=0, columnspan=2, pady=10, sticky="ew")

        # --- Frame Tabel Data ---
        table_frame = tk.Frame(root)
        table_frame.pack(fill="both", expand=True, padx=20, pady=10)

        # Treeview untuk Tabel
        columns = ("ID", "Tanaman", "Jumlah (Kg)", "Tanggal", "Lokasi")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=6)
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100, anchor="center")
        
        self.tree.pack(side="left", fill="both", expand=True)

        # Scrollbar untuk Tabel
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        scrollbar.pack(side="right", fill="y")
        self.tree.configure(yscrollcommand=scrollbar.set)

        # --- Frame Bawah (Aksi & Ringkasan) ---
        bottom_frame = tk.Frame(root, bg="#f0f4f1")
        bottom_frame.pack(fill="x", padx=20, pady=5)

        btn_hapus = tk.Button(bottom_frame, text="Hapus Data Terpilih", bg="#e53935", fg="white", command=self.hapus_data)
        btn_hapus.pack(side="left")

        self.lbl_total = tk.Label(bottom_frame, text="Total Berat Panen: 0 Kg", font=("Arial", 10, "bold"), bg="#f0f4f1", fg="#2e7d32")
        self.lbl_total.pack(side="right")

        # Data awal dummy (contoh)
        self.counter = 1
        self.muat_data_awal()

    def muat_data_awal(self):
        # Contoh data awal
        data_dummy = [
            ("Padi Ciherang", "500", "12-11-2026", "Blok A"),
            ("Jagung Manis", "250", "15-11-2026", "Blok B")
        ]
        for item in data_dummy:
            self.tree.insert("", "end", values=(self.counter, item[0], item[1], item[2], item[3]))
            self.counter += 1
        self.hitung_total()

    def tambah_data(self):
        tanaman = self.entry_tanaman.get()
        jumlah = self.entry_jumlah.get()
        tanggal = self.entry_tanggal.get()
        lokasi = self.entry_lokasi.get()

        # Validasi input kosong
        if not tanaman or not jumlah or not tanggal or not lokasi:
            messagebox.showerror("Error", "Semua kolom wajib diisi!")
            return

        # Validasi jumlah berupa angka
        try:
            float(jumlah)
        except ValueError:
            messagebox.showerror("Error", "Jumlah (Kg) harus berupa angka!")
            return

        # Masukkan ke tabel
        self.tree.insert("", "end", values=(self.counter, tanaman, jumlah, tanggal, lokasi))
        self.counter += 1

        # Bersihkan form input
        self.entry_tanaman.delete(0, tk.END)
        self.entry_jumlah.delete(0, tk.END)
        self.entry_tanggal.delete(0, tk.END)
        self.entry_lokasi.delete(0, tk.END)

        self.hitung_total()
        messagebox.showinfo("Sukses", "Data hasil panen berhasil ditambahkan!")

    def hapus_data(self):
        selected_items = self.tree.selection()
        if not selected_items:
            messagebox.showwarning("Peringatan", "Pilih data pada tabel yang ingin dihapus terlebih dahulu.")
            return

        for item in selected_items:
            self.tree.delete(item)
        
        self.hitung_total()
        messagebox.showinfo("Sukses", "Data berhasil dihapus.")

    def hitung_total(self):
        total = 0
        for row_id in self.tree.get_children():
            row_values = self.tree.item(row_id)["values"]
            total += float(row_values[2])
        self.lbl_total.config(text=f"Total Berat Panen: {total} Kg")

if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiPanenTani(root)
    root.mainloop()