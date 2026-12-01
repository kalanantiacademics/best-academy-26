import random
import time

def clear_screen():
    print("\n" * 2)

def tampilkan_status(hari, uang, kesehatan_pohon, air, pupuk, buah_siap_panen, total_panen):
    print("=" * 40)
    print(f" 🥭  PELEM HARVEST - HARI KE-{hari}  🥭")
    print("=" * 40)
    print(f" 💰 Uang            : Rp {uang:,}")
    print(f" 🌱 Kesehatan Pohon : {kesehatan_pohon}%")
    print(f" 💧 Air             : {air}/100")
    print(f" 🧪 Pupuk           : {pupuk} stok")
    print(f" 🥭 Mangga Matang   : {buah_siap_panen} buah")
    print(f" 📦 Total Terjual   : {total_panen} buah")
    print("=" * 40)

def main():
    # Inisialisasi Variabel Game
    hari = 1
    uang = 50000
    kesehatan_pohon = 100
    air = 60
    pupuk = 2
    buah_siap_panen = 0
    total_panen = 0
    harga_per_mangga = 5000

    print("Selamat datang di PELEM HARVEST! 🌳")
    print("Kelola kebun mangga milikmu dan jadilah petani sukses!\n")
    time.sleep(1.5)

    while True:
        clear_screen()
        tampilkan_status(hari, uang, kesehatan_pohon, air, pupuk, buah_siap_panen, total_panen)
        
        print("\nPilih Aksi:")
        print("1. 💧 Siram Pohon (Air +30)")
        print("2. 🧪 Beri Pupuk (Tumbuhkan Buah)")
        print("3. 🧺 Panen Mangga")
        print("4. 🛒 Toko (Beli Pupuk / Upgrade)")
        print("5. ⏭️ Tidur (Lanjut ke Hari Berikutnya)")
        print("6. ❌ Keluar Game")
        
        pilihan = input("\nMasukkan pilihan (1-6): ").strip()

        if pilihan == '1':
            if air >= 80:
                print("\n⚠️ Tanah sudah cukup basah, tidak perlu disiram lagi!")
            else:
                air = min(100, air + 30)
                print("\n💦 Anda menyiram pohon mangga. Segar sekali!")
            time.sleep(1.5)

        elif pilihan == '2':
            if pupuk > 0:
                if air >= 20:
                    pupuk -= 1
                    air -= 20
                    tambahan_buah = random.randint(3, 7)
                    buah_siap_panen += tambahan_buah
                    print(f"\n✨ Anda memberi pupuk! Tumbuh {tambahan_buah} mangga matang baru di pohon!")
                else:
                    print("\n⚠️ Air tidak cukup! Siram pohon terlebih dahulu (butuh minimal 20 air).")
            else:
                print("\n⚠️ Stok pupuk habis! Beli dulu di toko.")
            time.sleep(1.5)

        elif pilihan == '3':
            if buah_siap_panen > 0:
                pendapatan = buah_siap_panen * harga_per_mangga
                uang += pendapatan
                total_panen += buah_siap_panen
                print(f"\n🎉 Berhasil memanen dan menjual {buah_siap_panen} mangga seharga Rp {pendapatan:,}!")
                buah_siap_panen = 0
            else:
                print("\n⚠️ Belum ada mangga yang siap dipanen. Beri pupuk dulu!")
            time.sleep(1.5)

        elif pilihan == '4':
            print("\n--- 🛒 TOKO PERTANIAN ---")
            print("1. Beli 1 Pupuk (Rp 10.000)")
            print("2. Naikkan Kualitas Bibit (+Rp 2.000 / harga jual mangga) [Biaya: Rp 50.000]")
            print("3. Kembali")
            pilihan_toko = input("Pilih menu toko (1-3): ").strip()

            if pilihan_toko == '1':
                if uang >= 10000:
                    uang -= 10000
                    pupuk += 1
                    print("\n✅ Berhasil membeli 1 pupuk!")
                else:
                    print("\n❌ Uang tidak cukup!")
                time.sleep(1.5)
            elif pilihan_toko == '2':
                if uang >= 50000:
                    uang -= 50000
                    harga_per_mangga += 2000
                    print(f"\n✅ Upgrade berhasil! Harga jual mangga sekarang Rp {harga_per_mangga:,} / buah.")
                else:
                    print("\n❌ Uang tidak cukup (butuh Rp 50.000)!")
                time.sleep(1.5)

        elif pilihan == '5':
            # Pergantian Hari
            hari += 1
            air -= 15 # air berkurang tiap hari
            
            # Cek kondisi kesehatan pohon berdasarkan air
            if air < 20:
                kesehatan_pohon -= 15
                print("\n⚠️ Peringatan: Pohon kekeringan! Kesehatan menurun.")
            else:
                kesehatan_pohon = min(100, kesehatan_pohon + 5)

            if air < 0:
                air = 0

            # Cek kondisi game over
            if kesehatan_pohon <= 0:
                clear_screen()
                print("=" * 40)
                print(" 💀 GAME OVER - POHON MATI 💀")
                print("=" * 40)
                print(f"Pohon manggamu mati karena kurang perawatan di Hari ke-{hari}.")
                print(f"Total mangga yang pernah dipanen: {total_panen}")
                break

            print(f"\n💤 Hari berlalu... Sekarang Hari ke-{hari}.")
            time.sleep(1.5)

        elif pilihan == '6':
            print("\nTerima kasih sudah bermain PELEM HARVEST! Sampai jumpa 👋")
            break
        else:
            print("\n❌ Pilihan tidak valid, silakan masukkan angka 1-6.")
            time.sleep(1)

if __name__ == "__main__":
    main()