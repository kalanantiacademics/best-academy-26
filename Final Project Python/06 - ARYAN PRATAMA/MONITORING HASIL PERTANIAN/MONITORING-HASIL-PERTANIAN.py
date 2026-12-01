print("=== AGRI SUCCESS ===")
print(" MONITORING HASIL PERTANIAN")

while True:
    print("\n--- INPUT DATA PANEN ---")

    nama_petani = input("Nama_petani: ")
    nama_tanaman = input("Nama_tanaman: ")
    jumlah_buah = int(input("Jumlah panen (kg): "))
    target_hasil_panen = int(input("Target hasil panen (kg): "))

    print("\n--- HASIL PENILAIAN ---")

    if jumlah_buah >= target_hasil_panen:
        print("STATUS: BERHASIL")
        print("Panen apel mencapai target!")

    elif jumlah_buah >= target_hasil_panen * 0.8:
        print("STATUS: CUKUP BERHASIL")
        print("Panen apel hampir mencapai target.")

    else:
        print("STATUS: TIDAK BERHASIL")
        print("Hasil panen apel masih kurang.")

    print("\n--- LAPORAN HASIL PANEN ---")
    print("Nama petani : ", "Aryan")
    print(" Nama tanaman : ", "pohon apel")
    print("Jumlah panen : ", 50, "kg")
    print("Target panen : ", 150, "kg")

    ulang = input("\ninput panen lagi? (ya/tidak): ")
    if ulang.lower() != "ya":
        break

print("\nTerima kasih telah menggunakan")
print("         AGRI SUCCESS!")