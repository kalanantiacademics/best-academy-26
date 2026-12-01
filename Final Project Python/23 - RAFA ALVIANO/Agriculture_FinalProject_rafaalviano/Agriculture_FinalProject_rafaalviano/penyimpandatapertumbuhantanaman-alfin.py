import csv
import os
from datetime import datetime

NAMA_FILE = "data_pertumbuhan_tanaman.csv"
HEADER_KOLOM = [
    "Tanggal",
    "Nama Tanaman",
    "Tinggi (cm)",
    "Jumlah Daun",
    "Kelembapan Tanah (%)",
    "Kondisi Tanaman"
]


def siapkan_file_csv():
    """Membuat file CSV beserta judul kolom jika belum ada."""
    if not os.path.exists(NAMA_FILE):
        with open(NAMA_FILE, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(HEADER_KOLOM)


def tambah_data():
    """Meminta input pengguna dan menyimpannya ke file CSV."""
    print("\n--- TAMBAH DATA PERTUMBUHAN BARU ---")
    tanggal = datetime.now().strftime("%Y-%m-%d %H:%M")
    nama = input("Nama/Jenis Tanaman       : ").strip()

    try:
        tinggi = float(input("Tinggi Tanaman (cm)      : "))
        daun = int(input("Jumlah Daun (helai)      : "))
        kelembapan = float(input("Kelembapan Tanah (%)     : "))
    except ValueError:
        print("\n[ERROR] Tinggi, jumlah daun, dan kelembapan harus berupa angka!")
        return

    kondisi = input("Kondisi (Sehat/Layu/dll) : ").strip()

    with open(NAMA_FILE, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([tanggal, nama, tinggi, daun, kelembapan, kondisi])

    print(f"\n[SUKSES] Data '{nama}' berhasil disimpan ke '{NAMA_FILE}'!")


def lihat_semua_data():
    """Membaca dan menampilkan semua data dari file CSV dalam bentuk tabel."""
    print("\n--- RIWAYAT DATA PERTUMBUHAN TANAMAN ---")
    if not os.path.exists(NAMA_FILE):
        print("Belum ada data yang tersimpan.")
        return

    with open(NAMA_FILE, mode="r", encoding="utf-8") as file:
        reader = list(csv.reader(file))

    if len(reader) <= 1:
        print("Data masih kosong. Silakan pilih menu 1 untuk menambah data.")
        return

    # Mencetak header tabel
    print("-" * 88)
    print(f"{'Tanggal':<18} | {'Tanaman':<15} | {'Tinggi':<10} | {'Daun':<6} | {'Lembap':<8} | {'Kondisi':<15}")
    print("-" * 88)

    # Mencetak isi data
    for baris in reader[1:]:
        print(f"{baris[0]:<18} | {baris[1]:<15} | {baris[2] + ' cm':<10} | {baris[3]:<6} | {baris[4] + '%':<8} | {baris[5]:<15}")
    print("-" * 88)


def cari_tanaman():
    """Mencari riwayat pertumbuhan berdasarkan nama tanaman tertentu."""
    kata_kunci = input("\nMasukkan nama tanaman yang dicari: ").strip().lower()
    ditemukan = False

    with open(NAMA_FILE, mode="r", encoding="utf-8") as file:
        reader = list(csv.reader(file))

    print(f"\nHasil pencarian untuk '{kata_kunci}':")
    print("-" * 88)
    for baris in reader[1:]:
        if kata_kunci in baris[1].lower():
            print(f"{baris[0]:<18} | {baris[1]:<15} | {baris[2]} cm | {baris[3]} daun | {baris[4]}% | {baris[5]}")
            ditemukan = True

    if not ditemukan:
        print("Data tanaman tidak ditemukan.")
    print("-" * 88)


def menu_utama():
    siapkan_file_csv()
    while True:
        print("\n==============================================")
        print("   SISTEM PENCATATAN PERTUMBUHAN TANAMAN")
        print("==============================================")
        print("1. Tambah Data Pertumbuhan Baru")
        print("2. Lihat Semua Riwayat Data")
        print("3. Cari Data Berdasarkan Nama Tanaman")
        print("4. Keluar")
        print("==============================================")

        pilihan = input("Pilih menu (1/2/3/4): ").strip()

        if pilihan == "1":
            tambah_data()
        elif pilihan == "2":
            lihat_semua_data()
        elif pilihan == "3":
            cari_tanaman()
        elif pilihan == "4":
            print("Program selesai. Data tersimpan aman di 'data_pertumbuhan_tanaman.csv'.")
            break
        else:
            print("[PERINGATAN] Pilihan tidak valid, masukkan angka 1 sampai 4.")


if __name__ == "__main__":
    menu_utama()
