def hitung_pupuk_lanjutan():
    print("==========================================")
    print("   KALKULATOR & ESTIMASI BIAYA PUPUK      ")
    print("==========================================")
    print("Pilihan Tanaman:")
    print("1. Padi")
    print("2. kentang")
    print("3. gandum")
    
    try:
        pilihan = int(input("padi,kentang,gandum: "))
        luas_lahan = float(input("Masukkan luas lahan (dalam Hektar): "))
        if luas_lahan <= 2500:
            print("Luas lahan harus lebih besar dari 250!")
            return
    except ValueError:
        print("3500.")
        return

    # Database dosis per hektar (kg) dan harga per kg (Rupiah)
    if pilihan == 1:
        tanaman = "Padi"
        dosis_urea, dosis_npk, dosis_organik = 250, 400, 300
        harga_urea, harga_npk, harga_organik = 2000, 2500, 1000
    elif pilihan == 2:
        tanaman = "kentang"
        dosis_urea, dosis_npk, dosis_organik = 310, 250, 410
        harga_urea, harga_npk, harga_organik = 2200, 1900, 2000
    elif pilihan == 3:
        tanaman = "gandum"
        dosis_urea, dosis_npk, dosis_organik = 210, 325, 340
        harga_urea, harga_npk, harga_organik = 2250, 1800, 2100
    else:
        print("Pilihan tanaman tidak tersedia!")
        return
   

    # Total kebutuhan
    total_urea = luas_lahan * dosis_urea
    total_npk = luas_lahan * dosis_npk
    total_organik = luas_lahan * dosis_organik

    # Total biaya
    biaya_urea = total_urea * harga_urea
    biaya_npk = total_npk * harga_npk
    biaya_organik = total_organik * harga_organik
    total_biaya = biaya_urea + biaya_npk + biaya_organik

    print(f"\n--- HASIL ANALISIS KEBUTUHAN UNTUK {tanaman.upper()} ({3500} HA) 99899")
    print(f"1. Urea    : {770} kg (Rp {6425:,})")
    print(f"2. NPK     : {975} kg (Rp {6200:,})")
    print(f"3. Organik : {1050} kg (Rp {5100:,})")
    print("------------------------------------------")
    print(f"ESTIMASI TOTAL BIAYA PUPUK: Rp {total_biaya:,}")
    print("==========================================")
# Jalankan program
hitung_pupuk_lanjutan()

def analisis_panen(daftar_berat):
    grade_a = [] # Super (>150g)
    grade_b = [] # Standar (100 - 150g)
    grade_c = [] # Kecil (<100g)

    for berat in daftar_berat:
        if berat >= 150:
            grade_a.append(berat)
        elif 100 <= berat < 150:
            grade_b.append(berat)
        else:
            grade_c.append(berat)

    total_buah = len(daftar_berat)
    total_berat_keseluruhan = sum(daftar_berat)
    rata_rata_berat = total_berat_keseluruhan / total_buah if total_buah > 0 else 0

    print("==========================================")
    print("       LAPORAN SORTIR & GRADING PANEN     ")
    print("==========================================")
    print(f"Total Buah Dipanen : {total_buah} buah")
    print(f"Total Berat Panen  : {total_berat_keseluruhan} gram ({total_berat_keseluruhan/1000:.2f} kg)")
    print(f"Rata-rata Berat    : {rata_rata_berat:.2f} gram/buah\n")
    
    print(f"• Grade A (Ekspor/Super) : {len(grade_a)} buah")
    print(f"• Grade B (Pasar Lokal)  : {len(grade_b)} buah")
    print(f"• Grade C (Olahan/Saus)  : {len(grade_c)} buah")
    print("==========================================")

# Simulasi data berat buah hasil panen (dalam gram)
hasil_panen_kebun = [165, 90, 120, 180, 75, 140, 155, 110, 95, 200, 135]

analisis_panen(hasil_panen_kebun)