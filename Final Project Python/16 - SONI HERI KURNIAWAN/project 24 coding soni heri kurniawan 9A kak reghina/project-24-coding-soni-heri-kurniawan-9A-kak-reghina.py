    def hitung_pupuk():
        print("====================================================")
        # Konsol panduan dosis rekomendasi pupuk standar resmi per hektar
        print("   PROGRAM PENGHITUNG KEBUTUHAN PUPUK TANAMAN       ")
        print("====================================================")
        print("Pilih Jenis Tanaman:")
        print("1. Padi   (Urea: 250 kg/ha, NPK: 300 kg/ha)")
        print("2. Jagung (Urea: 300 kg/ha, NPK: 200 kg/ha)")
        print("3. Cabai  (Urea: 150 kg/ha, NPK: 400 kg/ha)")
        print("----------------------------------------------------")
    
        # Meminta input pengguna dengan penanganan error sederhana
        try:
            pilihan = int(input("Masukkan nomor tanaman (1-3): "))
            luas_m2 = float(input("Masukkan luas lahan tanaman Anda (dalam meter persegi/m²): "))
        except ValueError:
            print("\n[Error] Input harus berupa angka. Silakan coba lagi.")
            return
    
        # Konversi luas lahan dari m² ke Hektar (1 Hektar = 10.000 m²)
        luas_ha = luas_m2 / 10000
    
        # Menentukan dosis pupuk berdasarkan pilihan jenis tanaman
        if pilihan == 1:
            nama_tanaman = "Padi"
            dosis_urea_per_ha = 250
            dosis_npk_per_ha = 300
        elif pilihan == 2:
            nama_tanaman = "Jagung"
            dosis_urea_per_ha = 300
            dosis_npk_per_ha = 200
        elif pilihan == 3:
            nama_tanaman = "Cabai"
            dosis_urea_per_ha = 150
            dosis_npk_per_ha = 400
        else:
            print("\n[Error] Pilihan tanaman tidak valid.")
            return
    
        # Rumus menghitung total kebutuhan pupuk
        total_urea = luas_ha * dosis_urea_per_ha
        total_npk = luas_ha * dosis_npk_per_ha
    
        # Menampilkan hasil analisis perhitungan kepada petani/pengguna
        print("\n======================= HASIL =======================")
        print(f"Jenis Tanaman : {nama_tanaman}")
        print(f"Luas Lahan    : {luas_m2} m² ({luas_ha:.4f} Hektar)")
        print("----------------------------------------------------")
        print(f"Total Kebutuhan Pupuk:")
        print(f"• Pupuk Urea  : {total_urea:.2f} kg")
        print(f"• Pupuk NPK   : {total_npk:.2f} kg")
        print("====================================================")
    
    # Menjalankan fungsi program
    if __name__ == "__main__":
        hitung_pupuk()