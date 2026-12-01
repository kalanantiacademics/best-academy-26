import customtkinter as ctk

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("green")

class AplikasiTanaman(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Aplikasi Merawat Tanaman")
        self.geometry("450x420")
        self.resizable(False, False)

        self.label_judul = ctk.CTkLabel(self, text="Cek Kelembapan Tanah (1-100%):", font=("Arial", 14, "bold"))
        self.label_judul.pack(pady=20)

        self.input_kelembapan = ctk.CTkEntry(self, placeholder_text="Contoh: 40", width=200)
        self.input_kelembapan.pack(pady=10)

        self.btn_proses = ctk.CTkButton(self, text="Cek Kondisi Tanaman", command=self.proses_perawatan)
        self.btn_proses.pack(pady=15)

        self.label_hasil = ctk.CTkLabel(self, text="", font=("Arial", 12))
        self.label_hasil.pack(pady=10)

    def proses_perawatan(self):
        try:
            kelembapan = int(self.input_kelembapan.get())
            print(f"\n[SENSING] Kelembapan tanah terdeteksi: {kelembapan}%")

            tangki_air = 3
            print("Memulai proses pemeriksaan sistem irigasi:")
            while tangki_air > 0:
                print(f" - Memeriksa level air tangki... sisa {tangki_air} liter")
                tangki_air -= 1

            if kelembapan < 30:
                saran = "Status: Tanah Sangat Kering!\nTindakan: Siram tanaman dengan 500ml air segera."
                print("Hasil: Perlu penyiraman ekstra.")
            elif kelembapan >= 30 and kelembapan <= 60:
                saran = "Status: Kelembapan Ideal.\nTindakan: Berikan sedikit air dan pastikan mendapat sinar matahari."
                print("Hasil: Kondisi tanaman optimal.")
            elif kelembapan > 60 and kelembapan <= 100:
                saran = "Status: Tanah Sangat Basah!\nTindakan: Hentikan penyiraman agar akar tidak busuk."
                print("Hasil: Terlalu banyak air.")
            else:
                saran = "Nilai kelembapan tidak valid! (Harus 1 - 100%)"
                print("Hasil: Input di luar jangkauan.")

            self.label_hasil.configure(text=saran)

        except ValueError:
            pesan_error = "Error: Masukkan angka kelembapan yang valid!"
            print(f"[ERROR] {pesan_error}")
            self.label_hasil.configure(text=pesan_error)

if __name__ == "__main__":
    app = AplikasiTanaman()
    app.mainloop()