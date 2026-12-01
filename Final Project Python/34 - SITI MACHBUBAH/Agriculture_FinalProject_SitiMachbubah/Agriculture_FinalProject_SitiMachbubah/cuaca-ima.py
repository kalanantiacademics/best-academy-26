import csv
import os
import json
import urllib.request
import urllib.parse
import urllib.error
from datetime import datetime

FILE_CUACA = "riwayat_cuaca_pertanian.csv"


def siapkan_file():
    """Membuat file CSV untuk menyimpan riwayat pengecekan cuaca jika belum ada."""
    if not os.path.exists(FILE_CUACA):
        with open(FILE_CUACA, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Waktu Cek", "Kota", "Kondisi Cuaca", "Suhu (°C)", "Kelembapan Udara (%)", "Rekomendasi Penyiraman"])


def simpan_riwayat(kota, kondisi, suhu, kelembapan, rekomendasi):
    """Menyimpan hasil pengecekan cuaca ke file CSV."""
    waktu = datetime.now().strftime("%Y-%m-%d %H:%M")
    with open(FILE_CUACA, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([waktu, kota, kondisi, suhu, kelembapan, rekomendasi])


def buat_rekomendasi(kondisi_cuaca, suhu, kelembapan):
    """Memberikan saran penyiraman tanaman berdasarkan kondisi cuaca."""
    kondisi_lower = kondisi_cuaca.lower()

    if "rain" in kondisi_lower or "drizzle" in kondisi_lower or "thunder" in kondisi_lower or "hujan" in kondisi_lower:
        return "TUNDA PENYIRAMAN (Sedang/akan hujan, tanah akan basah alami)"
    elif suhu >= 32 and kelembapan < 60:
        return "SIRAM EKSTRA (Cuaca panas & udara kering, penguapan sangat cepat)"
    elif kelembapan >= 85:
        return "KURANGI AIR (Udara sangat lembap, cegah jamur pada akar)"
    else:
        return "SIRAM NORMAL (Cuaca ideal untuk jadwal penyiraman rutin)"


def cek_cuaca_realtime():
    """Mengambil data cuaca langsung dari internet menggunakan library bawaan Python."""
    print("\n--- CEK CUACA REAL-TIME & REKOMENDASI TANAMAN ---")
    kota = input("Masukkan Nama Kota (contoh: Gresik, Surabaya, Malang): ").strip()

    if not kota:
        print("[PERINGATAN] Nama kota tidak boleh kosong!")
        return

    print(f"Mengambil data cuaca terbaru untuk kota '{kota}'...")

    try:
        kota_url = urllib.parse.quote(kota)
        url = f"https://wttr.in{kota_url}?format=j1"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})

        with urllib.request.urlopen(req, timeout=10) as response:
            hasil_teks = response.read().decode("utf-8")
            data = json.loads(hasil_teks)

        kondisi_saat_ini = data["current_condition"]
        suhu = float(kondisi_saat_ini["temp_C"])
        kelembapan = float(kondisi_saat_ini["humidity"])
        kecepatan_angin = kondisi_saat_ini["windspeedKmph"]
        deskripsi = kondisi_saat_ini["weatherDesc"]["value"]

        rekomendasi = buat_rekomendasi(deskripsi, suhu, kelembapan)

        print("\n" + "=" * 60)
        print(f"   LAPORAN CUACA SAAT INI: {kota.upper()}")
        print("=" * 60)
        print(f"Kondisi Langit   : {deskripsi}")
        print(f"Suhu Udara       : {suhu}°C")
        print(f"Kelembapan Udara : {kelembapan}%")
        print(f"Kecepatan Angin  : {kecepatan_angin} km/jam")
        print("-" * 60)
        print(f"SARAN PERTANIAN  : {rekomendasi}")
        print("=" * 60)

        simpan_riwayat(kota.title(), deskripsi, suhu, kelembapan, rekomendasi)
        print(f"[SUKSES] Data cuaca disimpan ke '{FILE_CUACA}'.")

    except urllib.error.URLError:
        print("\n[ERROR] Gagal mengambil data cuaca. Periksa koneksi internet Anda.")
    except (KeyError, IndexError, json.JSONDecodeError):
        print("\n[ERROR] Nama kota tidak ditemukan. Coba gunakan nama kota besar terdekat.")


def lihat_riwayat_cuaca():
    """Menampilkan riwayat pengecekan cuaca dari file CSV."""
    print("\n--- RIWAYAT PEMANTAUAN CUACA ---")
    if not os.path.exists(FILE_CUACA):
        print("Belum ada data cuaca tersimpan.")
        return

    with open(FILE_CUACA, mode="r", encoding="utf-8") as file:
        data = list(csv.reader(file))

    if len(data) <= 1:
        print("Riwayat masih kosong.")
        return

    print("-" * 95)
    print(f"{'Waktu':<17} | {'Kota':<13} | {'Cuaca':<18} | {'Suhu':<7} | {'Lembap':<7} | {'Rekomendasi'}")
    print("-" * 95)
    for row in data[1:]:
        print(f"{row:<17} | {row:<13} | {row:<18} | {row+'°C':<7} | {row+'%':<7} | {row}")
    print("-" * 95)


def menu_utama():
    siapkan_file()
    while True:
        print("\n==============================================")
        print("     SISTEM MONITORING CUACA PERTANIAN")
        print("==============================================")
        print("1. Cek Cuaca Kota Saat Ini (Online)")
        print("2. Lihat Riwayat Data Cuaca")
        print("3. Keluar")
        print("==============================================")

        pilihan = input("Pilih menu (1/2/3): ").strip()

        if pilihan == "1":
            cek_cuaca_realtime()
        elif pilihan == "2":
            lihat_riwayat_cuaca()
        elif pilihan == "3":
            print("Program cuaca ditutup.")
            break
        else:
            print("[PERINGATAN] Pilihan tidak valid, masukkan angka 1, 2, atau 3.")


if __name__ == "__main__":
    menu_utama()
