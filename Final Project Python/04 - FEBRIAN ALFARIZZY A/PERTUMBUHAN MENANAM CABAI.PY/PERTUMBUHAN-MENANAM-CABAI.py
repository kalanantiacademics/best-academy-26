print("🌶️ TATA CARA PERTANIAN CABAI 🌶️\n")

print("--- 1. Tahapan Pertumbuhan Cabai ---")
tahapan = [
    "1. Benih Cabai",
    "2. Bibit cabai",
    "3. Daun Cabai",
    "4. Tanaman muda",
    "5. Tanaman dewasa",
    "6. Cabai siap panen"
]

for tahap in tahapan:
    print(tahap)

print("Selamat! Tanaman cabai siap dipanen.\n")


print("--- 2. Program Penyiraman Tanaman Cabai ---")
kelembapan = 25

if kelembapan < 40:
    print("Tanah kering!")
    print("Tanaman perlu disiram.")
elif kelembapan >= 40 and kelembapan <= 70:
    print("Tanah cukup lembap.")
    print("Tanaman tidak perlu disiram.")
else:
    print("Tanah terlalu basah!")
    print("Hindari penyiraman.")

print()


print("--- 3. 💩 Menghitung Biaya Pupuk Cabai 💩 ---")
jumlah_pupuk = 10
harga_pupuk = 40000

total_biaya = jumlah_pupuk * harga_pupuk

print(f"Jumlah pupuk: {jumlah_pupuk} kg 💩")
print(f"Harga per kg: Rp {harga_pupuk:,}")
print(f"Total biaya: Rp {total_biaya:,}\n")


print("--- 4. Menghitung Hasil Panen Cabai ---")
jumlah_tanaman = 20
hasil_per_tanaman = 4

total_panen = jumlah_tanaman * hasil_per_tanaman

print(f"Jumlah tanaman: {jumlah_tanaman}")
print(f"Hasil setiap tanaman: {hasil_per_tanaman} kg")
print(f"Total hasil panen: {total_panen} kg\n")


print("--- 5. Menghitung Keuntungan Petani Cabai ---")
hasil_panen = 200
harga_jual = 16000
modal = 800000

pendapatan = hasil_panen * harga_jual
keuntungan = pendapatan - modal

print(f"Hasil panen: {hasil_panen} kg")
print(f"Pendapatan: Rp {pendapatan:,}")
print(f"Modal: Rp {modal:,}")
print(f"Keuntungan: Rp {keuntungan:,}")