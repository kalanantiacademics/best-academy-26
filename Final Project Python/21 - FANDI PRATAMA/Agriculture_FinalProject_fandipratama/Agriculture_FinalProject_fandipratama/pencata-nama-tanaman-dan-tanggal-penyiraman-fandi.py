import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime

class AplikasiTanaman:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi Pencatat Tanaman & Penyiraman")
        self.root.geometry("600x450")
        self.root.config(bg="#f0f4f1")

        # Judul Aplikasi
        title_label = tk.Label(root, text="🌱 Pencatat Tanaman & Penyiraman", font=("Arial", 16, "bold"), bg="#f0f4f1", fg="#2e5a27")
        title_label.pack(pady=10)

        # Frame Form Input
        form_frame = tk.LabelFrame(root, text=" Tambah Tanaman Baru ", font=("Arial", 10, "bold"), bg="#f0f4f1", fg="#2e5a27", padx=10, pady=10)
        form_frame.pack(fill="x", padx=20, pady=5)

        tk.Label(form_frame, text="Nama Tanaman:", bg="#f0f4f1").grid(row=0, column=0, sticky="w", pady=2)
        self.entry_nama = tk.Entry(form_frame, width=25, font=("Arial", 10))
        self.entry_nama.grid(row=0, column=1, padx=5, pady=2)

        tk.Label(form_frame, text="Jenis / Ruangan:", bg="#f0f4f1").grid(row=1, column=0, sticky="w", pady=2)
        self.entry_jenis = tk.Entry(form_frame, width=25, font=("Arial", 10))
        self.entry_jenis.grid(row=1, column=1, padx=5, pady=2)

        btn_tambah = tk.Button(form_frame, text="Simpan Tanaman", bg="#4CAF50", fg="white", font=("Arial", 9, "bold"), command=self.tambah_tanaman)
        btn_tambah.grid(row=0, column=2, rowspan=2, padx=15, sticky="nsew")

        # Frame Tabel Data
        table_frame = tk.Frame(root, bg="#f0f4f1")
        table_frame.pack(fill="both", expand=True, padx=20, pady=10)

        # Treeview (Tabel)
        columns = ("No", "Nama Tanaman", "Jenis/Lokasi", "Terakhir Disiram")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=8)
        
        self.tree.heading("No", text="No")
        self.tree.heading("Nama Tanaman", text="Nama Tanaman")
        self.tree.heading("Jenis/Lokasi", text="Jenis / Lokasi")
        self.tree.heading("Terakhir Disiram", text="Terakhir Disiram")

        self.tree.column("No", width=40, anchor="center")
        self.tree.column("Nama Tanaman", width=150)
        self.tree.column("Jenis/Lokasi", width=130)
        self.tree.column("Terakhir Disiram", width=160, anchor="center")

        # Scrollbar untuk Tabel
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Frame Tombol Aksi Bawah
        action_frame = tk.Frame(root, bg="#f0f4f1")
        action_frame.pack(fill="x", padx=20, pady=10)

        btn_siram = tk.Button(action_frame, text="💧 Catat Penyiraman Hari Ini", bg="#2196F3", fg="white", font=("Arial", 9, "bold"), command=self.siram_tanaman)
        btn_siram.pack(side="left", padx=5)

        btn_hapus = tk.Button(action_frame, text="🗑️ Hapus Tanaman", bg="#f44336", fg="white", font=("Arial", 9, "bold"), command=self.hapus_tanaman)
        btn_hapus.pack(side="left", padx=5)

        # Dummy Data Awal
        self.muat_data_awal()

    def muat_data_awal(self):
        sample_data = [
            ("Monstera Deliciosa", "Indoor / Ruang Tamu", "15 Nov 2026 08:30"),
            ("Lidah Mertua", "Indoor / Kamar Tidur", "12 Nov 2026 10:15"),
            ("Sirih Gading", "Outdoor / Teras", "16 Nov 2026 07:00")
        ]
        for i, data in enumerate(sample_data, start=1):
            self.tree.insert("", "end", values=(i, data[0], data[1], data[2]))

    def tambah_tanaman(self):
        nama = self.entry_nama.get().strip()
        jenis = self.entry_jenis.get().strip()

        if not nama or not jenis:
            messagebox.showwarning("Peringatan", "Nama tanaman dan jenis/lokasi tidak boleh kosong!")
            return

        waktu_sekarang = datetime.now().strftime("%d %b %Y %H:%M")
        jumlah_baris = len(self.tree.get_children()) + 1

        self.tree.insert("", "end", values=(jumlah_baris, nama, jenis, waktu_sekarang))
        
        # Bersihkan input
        self.entry_nama.delete(0, tk.END)
        self.entry_jenis.delete(0, tk.END)
        messagebox.showinfo("Sukses", "Tanaman baru berhasil ditambahkan!")

    def siram_tanaman(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Peringatan", "Pilih baris tanaman yang ingin disiram terlebih dahulu!")
            return

        waktu_sekarang = datetime.now().strftime("%d %b %Y %H:%M")
        
        for item in selected_item:
            current_values = self.tree.item(item, "values")
            # Update kolom terakhir (indeks 3) dengan waktu sekarang
            self.tree.item(item, values=(current_values[0], current_values[1], current_values[2], waktu_sekarang))

        messagebox.showinfo("Berhasil", "Jadwal penyiraman diperbarui ke waktu sekarang! 💧")

    def hapus_tanaman(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Peringatan", "Pilih tanaman yang ingin dihapus!")
            return

        konfirmasi = messagebox.askyesno("Konfirmasi", "Apakah Anda yakin ingin menghapus tanaman ini?")
        if konfirmasi:
            for item in selected_item:
                self.tree.delete(item)
            
            # Rapikan ulang nomor urut
            for index, item in enumerate(self.tree.get_children(), start=1):
                val = self.tree.item(item, "values")
                self.tree.item(item, values=(index, val[1], val[2], val[3]))

if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiTanaman(root)
    root.mainloop()