import time
import random
from datetime import datetime

# ==========================================
# KONFIGURASI SISTEM PENYIRAMAN OTOMATIS
# ==========================================
BATAS_KERING = 35.0       # Pompa menyala jika kelembapan di bawah 35%
BATAS_IDEAL = 70.0        # Pompa berhenti menyiram saat mencapai 70%
KECEPATAN_SIRAM = 8.5     # Kenaikan kelembapan (%) per siklus saat disiram
KECEPATAN_UAP = 2.0       # Penurunan kelembapan (%) akibat penguapan alami
JEDA_CEK_DETIK = 2        # Waktu jeda antar pengecekan sensor (detik)

# Kondisi awal simulasi
kelembapan_tanah = 45.0
status_pompa = False
total_penyiraman = 0


def dapatkan_waktu():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def baca_sensor():
    global kelembapan_tanah
    if status_pompa:
        kelembapan_tanah += KECEPATAN_SIRAM + random.uniform(-1.0, 1.5)
    else:
        kelembapan_tanah -= KECEPATAN_UAP + random.uniform(0.0, 1.5)

    kelembapan_tanah = max(0.0, min(100.0, kelembapan_tanah))
    return round(kelembapan_tanah, 1)


def simpan_log(pesan):
    with open("log_penyiraman.txt", "a", encoding="utf-8") as file:
        file.write(f"[{dapatkan_waktu()}] {pesan}\n")


def jalankan_sistem():
    global status_pompa, total_penyiraman

    print("=" * 55)
    print("      SISTEM PENYIRAMAN TANAMAN OTOMATIS AKTIF")
    print("=" * 55)
    print(f"Target Batas Kering : < {BATAS_KERING}%")
    print(f"Target Batas Ideal  : >= {BATAS_IDEAL}%")
    print("Tekan Ctrl + C di terminal untuk menghentikan sistem.\n")

    simpan_log("Sistem penyiraman otomatis dinyalakan.")

    try:
        while True:
            nilai_kelembapan = baca_sensor()
            waktu_sekarang = dapatkan_waktu()

            if nilai_kelembapan < BATAS_KERING and not status_pompa:
                status_pompa = True
                total_penyiraman += 1
                aksi = "POMPA MENYALA (Mulai Menyiram)"
                simpan_log(f"Kelembapan {nilai_kelembapan}% -> {aksi}")

            elif nilai_kelembapan >= BATAS_IDEAL and status_pompa:
                status_pompa = False
                aksi = "POMPA MATI (Target Kelembapan Tercapai)"
                simpan_log(f"Kelembapan {nilai_kelembapan}% -> {aksi}")

            elif status_pompa:
                aksi = "POMPA MENYALA (Sedang Menyiram...)"
            else:
                aksi = "STANDBY (Kondisi Tanah Aman)"

            print(f"[{waktu_sekarang}] Kelembapan: {nilai_kelembapan:>5}% | Status: {aksi}")
            time.sleep(JEDA_CEK_DETIK)

    except KeyboardInterrupt:
        print("\n" + "=" * 55)
        print("SISTEM DIHENTIKAN OLEH PENGGUNA.")
        print(f"Total siklus penyiraman dilakukan: {total_penyiraman} kali.")
        print("Riwayat lengkap tersimpan di file 'log_penyiraman.txt'.")
        print("=" * 55)
        simpan_log(f"Sistem dimatikan. Total penyiraman: {total_penyiraman} kali.")


if __name__ == "__main__":
    jalankan_sistem()
