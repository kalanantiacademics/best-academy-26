import sqlite3
from tkinter import END, VERTICAL, LEFT, RIGHT, Y, Tk, messagebox, ttk

# Inisialisasi Database SQLite
def init_db():
    conn = sqlite3.connect("plant_growth.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            plant_name TEXT NOT NULL,
            date TEXT NOT NULL,
            height REAL NOT NULL,
            notes TEXT
        )
    """)
    conn.commit()
    conn.close()

class PlantGrowthApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi Pencatat Pertumbuhan Tanaman")
        self.root.geometry("780x540")
        self.root.minsize(720, 500)

        # Warna Tema
        self.bg_color = "#F4F9F4"      # Hijau sangat muda (latar belakang utama)
        self.primary_color = "#2D6A4F" # Hijau tua (aksen utama)
        self.accent_color = "#52B788"  # Hijau sedang (tombol)
        
        self.root.configure(bg=self.bg_color)

        init_db()
        self.setup_styles()

        # Judul Aplikasi
        title_label = ttk.Label(root, text="🌱 Pencatatan Pertumbuhan Tanaman", font=("Segoe UI", 16, "bold"), style="Title.TLabel")
        title_label.pack(pady=15)

        # Frame Form Input
        form_frame = ttk.LabelFrame(root, text=" Form Input Data Tanaman ", padding=10)
        form_frame.pack(fill="x", padx=20, pady=5)

        # Input Nama Tanaman
        ttk.Label(form_frame, text="Nama Tanaman:").grid(row=0, column=0, sticky="w", padx=10, pady=8)
        self.name_entry = ttk.Entry(form_frame, width=25)
        self.name_entry.grid(row=0, column=1, padx=10, pady=8)

        # Input Tanggal
        ttk.Label(form_frame, text="Tanggal (YYYY-MM-DD):").grid(row=0, column=2, sticky="w", padx=10, pady=8)
        self.date_entry = ttk.Entry(form_frame, width=20)
        self.date_entry.grid(row=0, column=3, padx=10, pady=8)

        # Input Tinggi
        ttk.Label(form_frame, text="Tinggi (cm):").grid(row=1, column=0, sticky="w", padx=10, pady=8)
        self.height_entry = ttk.Entry(form_frame, width=25)
        self.height_entry.grid(row=1, column=1, padx=10, pady=8)

        # Input Catatan
        ttk.Label(form_frame, text="Catatan / Kondisi:").grid(row=1, column=2, sticky="w", padx=10, pady=8)
        self.notes_entry = ttk.Entry(form_frame, width=20)
        self.notes_entry.grid(row=1, column=3, padx=10, pady=8)

        # Frame Tombol Aksi
        btn_frame = ttk.Frame(root)
        btn_frame.pack(pady=12)

        ttk.Button(btn_frame, text="💾 Simpan Data", command=self.add_record, style="Primary.TButton").pack(side=LEFT, padx=6)
        ttk.Button(btn_frame, text="🗑️ Hapus Terpilih", command=self.delete_record, style="Danger.TButton").pack(side=LEFT, padx=6)
        ttk.Button(btn_frame, text="🔄 Muat Ulang", command=self.load_data, style="Secondary.TButton").pack(side=LEFT, padx=6)

        # Frame Tabel Data (Treeview)
        table_frame = ttk.Frame(root)
        table_frame.pack(fill="both", expand=True, padx=20, pady=10)

        self.tree = ttk.Treeview(table_frame, columns=("ID", "Nama Tanaman", "Tanggal", "Tinggi (cm)", "Catatan"), show="headings", style="Custom.Treeview")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Nama Tanaman", text="Nama Tanaman")
        self.tree.heading("Tanggal", text="Tanggal")
        self.tree.heading("Tinggi (cm)", text="Tinggi (cm)")
        self.tree.heading("Catatan", text="Catatan")

        self.tree.column("ID", width=40, anchor="center")
        self.tree.column("Nama Tanaman", width=150)
        self.tree.column("Tanggal", width=110, anchor="center")
        self.tree.column("Tinggi (cm)", width=100, anchor="center")
        self.tree.column("Catatan", width=240)

        scrollbar = ttk.Scrollbar(table_frame, orient=VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side=LEFT, fill="both", expand=True)
        scrollbar.pack(side=RIGHT, fill=Y)

        # Muat data awal saat aplikasi dibuka
        self.load_data()

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        # Konfigurasi Warna Umum
        style.configure(".", background=self.bg_color, font=("Segoe UI", 10))
        style.configure("Title.TLabel", foreground=self.primary_color, background=self.bg_color)
        
        # Style LabelFrame
        style.configure("TLabelframe", background=self.bg_color, bordercolor=self.accent_color)
        style.configure("TLabelframe.Label", foreground=self.primary_color, background=self.bg_color, font=("Segoe UI", 11, "bold"))

        # Style Tabel (Treeview)
        style.configure("Custom.Treeview", 
                        background="white", 
                        fieldbackground="white", 
                        foreground="#333333",
                        rowheight=25)
        style.configure("Custom.Treeview.Heading", 
                        background=self.primary_color, 
                        foreground="white", 
                        font=("Segoe UI", 10, "bold"))
        style.map("Custom.Treeview", background=[('selected', self.accent_color)])

    def add_record(self):
        name = self.name_entry.get().strip()
        date = self.date_entry.get().strip()
        height = self.height_entry.get().strip()
        notes = self.notes_entry.get().strip()

        if not name or not date or not height:
            messagebox.showerror("Error", "Nama, Tanggal, dan Tinggi wajib diisi!")
            return

        try:
            height_val = float(height)
        except ValueError:
            messagebox.showerror("Error", "Tinggi tanaman harus berupa angka (cm)!")
            return

        conn = sqlite3.connect("plant_growth.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO records (plant_name, date, height, notes) VALUES (?, ?, ?, ?)",
                       (name, date, height_val, notes))
        conn.commit()
        conn.close()

        messagebox.showinfo("Sukses", "Data pertumbuhan berhasil disimpan!")
        self.clear_form()
        self.load_data()

    def delete_record(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Peringatan", "Pilih data pada tabel yang ingin dihapus terlebih dahulu!")
            return

        if messagebox.askyesno("Konfirmasi", "Apakah Anda yakin ingin menghapus data ini?"):
            item_id = self.tree.item(selected_item)["values"][0]
            conn = sqlite3.connect("plant_growth.db")
            cursor = conn.cursor()
            cursor.execute("DELETE FROM records WHERE id = ?", (item_id,))
            conn.commit()
            conn.close()

            messagebox.showinfo("Sukses", "Data berhasil dihapus!")
            self.load_data()

    def load_data(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        conn = sqlite3.connect("plant_growth.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM records ORDER BY date DESC")
        rows = cursor.fetchall()
        for row in rows:
            self.tree.insert("", END, values=row)
        conn.close()

    def clear_form(self):
        self.name_entry.delete(0, END)
        self.date_entry.delete(0, END)
        self.height_entry.delete(0, END)
        self.notes_entry.delete(0, END)

if __name__ == "__main__":
    root = Tk()
    app = PlantGrowthApp(root)
    root.mainloop()