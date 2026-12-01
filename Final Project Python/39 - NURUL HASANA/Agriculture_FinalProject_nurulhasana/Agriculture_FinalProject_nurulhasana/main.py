riwayat = []

while True:
    print("\n####################")
    print("")
    print("")
    print("1. Tambah data penyiraman")
    print("2. lihat riwayat penyiraman")
    print("3. keluar")

    pilihan = input("pilih")

    if pilihan == "1":
        print("\n=== TAMBAH DATA TANAMAN ===")

        nama = input("nama tanaman: ")
        tanggal = input("tanggal penyiraman: ")
        catatan = input("catatan: ")

    data = ( 
    "nama": nama,
    "tanggal": tanggal,
    "catatan": catatan,
    }

    riwayat.append(data)

    print("\nData berhasil disimpan")

elif pilihan == "2":
    print("\n--- RIWAYAT PENYIRAMAN ---")

    if len(riwayat) == 0:
        print("belum ada data penyiraman.")

        else:
            for nomor, data in enumerate(riwayat, start=1):
                print(f"\nData ke-{nomor}")
                print("tanaman :", data["nama"])
                print("Tanggal :", data["tanggal"])
                print("Catatan :", data["catatan"])

 elif pilihan == "3":
    print("\nTerima kasih telah merawat tanaman")

    else:
        print(pilihan tidak valid!)

    