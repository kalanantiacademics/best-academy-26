import csv
import os
import time
import random
from datetime import datetime

FILE_RIWAYAT = "riwayat_penyiraman.csv"


def siapkan_file():
    """Membuat file CSV untuk menyimpan riwayat penyiraman jika belum ada."""
    if not os.path.exists(FILE_RIWAYAT):
        with open(FILE_RIWAYAT, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Waktu", "Nama Tanaman", "Mode", "Kelembapan Awal (%)", "Kelembapan Akhir (%)", "Durasi (Detik)"])


def catat_riwayat(tanaman, mode, awal, akhir, durasi):
    """Menyimpan catatan penyiraman ke file CSV."""
    waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(FILE_RIWAYAT, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([waktu, tanaman, mode, awal, akhir, durasi])


def mode_otomatis():
    """Menyiram tanaman otomatis berdasarkan batas kelembapan tanah."""
    print("\n--- MODE PENYIRAMAN OTOMATIS (SENSOR) ---")
    tanaman = input("Nama Tanaman          : ").strip() or "Tanaman Umum"
    try:
        batas_kering = float(input("Batas Kering (%) [misal 40] : "))
        target_basah = float(input("Target Basah (%) [misal 75] : "))
    except ValueError:
        print("[ERROR] Masukkan angka yang valid!")
        return

    if batas_kering >= target_basah:
        print("[ERROR] Batas kering harus lebih kecil dari target basah!")
        return

    kelembapan = round(random.uniform(25.0, 55.0), 1)
    pompa_nyala = False
    kelembapan_awal = kelembapan
    detik_siram = 0

    print(f"\nMemantau {tanaman}... (Tekan Ctrl + C untuk kembali ke menu)\n")
    try:
        while True:
            if kelembapan < batas_kering and not pompa_nyala:
                pompa_nyala = True
                kelembapan_awal = kelembapan
                detik_siram = 0
                print(f"[!] Tanah kering ({kelembapan}%). POMPA MENYALA...")

            if pompa_nyala:
                kelembapan = round(min(100.0, kelembapan + random.uniform(6.0, 10.0)), 1)
                detik_siram += 2
                print(f"    Menyiram... Kelembapan naik menjadi {kelembapan}%")

                if kelembapan >= target_basah:
                    pompa_nyala = False
                    print(f"[✓] Target tercapai ({kelembapan}%). POMPA MATI.")
                    catat_riwayat(tanaman, "Otomatis", kelembapan_awal, kelembapan, detik_siram)
                    print("    Riwayat penyiraman tersimpan.\n")
            else:
                kelembapan = round(max(0.0, kelembapan - random.uniform(2.0, 4.0)), 1)
                print(f"[STANDBY] Kelembapan {tanaman}: {kelembapan}%")

            time.sleep(2)
    except KeyboardInterrupt:
        print("\nPemantauan dihentikan. Kembali ke menu utama.")


def mode_manual():
    """Menyiram tanaman sesuai durasi waktu yang ditentukan pengguna."""
    print("\n--- MODE PENYIRAMAN MANUAL (TIMER) ---")
    tanaman = input("Nama Tanaman             : ").strip() or "Tanaman Umum"
    try:
        durasi = int(input("Durasi Penyiraman (detik): "))
    except ValueError:
        print("[ERROR] Durasi harus berupa angka bulat!")
        return

    kelembapan_awal = round(random.uniform(30.0, 50.0), 1)
    print(f"\nMenyalakan pompa untuk {tanaman} selama {durasi} detik...")

    for sisa in range(durasi, 0, -1):
        print(f"Pompa menyala... Sisa waktu: {sisa} detik", end="\r")
        time.sleep(1)

    kelembapan_akhir = round(min(100.0, kelembapan_awal + (durasi * 3.5)), 1)
    print(f"\n[✓] Penyiraman selesai! Kelembapan naik dari {kelembapan_awal}% ke {kelembapan_akhir}%.")
    catat_riwayat(tanaman, "Manual Timer", kelembapan_awal, kelembapan_akhir, durasi)


def lihat_riwayat():
    """Menampilkan daftar riwayat penyiraman dari file CSV."""
    print("\n--- RIWAYAT PENYIRAMAN TANAMAN ---")
    if not os.path.exists(FILE_RIWAYAT):
        print("Belum ada riwayat penyiraman.")
        return

    with open(FILE_RIWAYAT, mode="r", encoding="utf-8") as file:
        data = list(csv.reader(file))

    if len(data) <= 1:
        print("Riwayat masih kosong.")
        return

    print("-" * 85)
    print(f"{'Waktu':<20} | {'Tanaman':<15} | {'Mode':<12} | {'Awal':<7} | {'Akhir':<7} | {'Durasi':<8}")
    print("-" * 85)
    for row in data[1:]:
        print(f"{row[0]:<20} | {row[1]:<15} | {row[2]:<12} | {row[3]+'%':<7} | {row[4]+'%':<7} | {row[5]+' dtk':<8}")
    print("-" * 85)


def menu():
    siapkan_file()
    while True:
        print("\n==============================================")
        print("       SISTEM KONTROL PENYIRAMAN TANAMAN")
        print("==============================================")
        print("1. Penyiraman Otomatis (Sensor Kelembapan)")
        print("2. Penyiraman Manual (Timer Detik)")
        print("3. Lihat Riwayat Penyiraman")
        print("4. Keluar")
        print("==============================================")

        pilih = input("Pilih menu (1/2/3/4): ").strip()
        if pilih == "1":
            mode_otomatis()
        elif pilih == "2":
            mode_manual()
        elif pilih == "3":
            lihat_riwayat()
        elif pilih == "4":
            print("Sistem penyiraman ditutup.")
            break
        else:
            print("[PERINGATAN] Pilihan tidak valid.")


if __name__ == "__main__":
    menu()
