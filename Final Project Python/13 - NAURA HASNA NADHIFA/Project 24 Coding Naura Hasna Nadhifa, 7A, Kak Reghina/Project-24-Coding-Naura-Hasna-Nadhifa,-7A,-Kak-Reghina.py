
# SISTEM PREDIKSI HASIL PANEN

print("===================================")
print("   SISTEM PREDIKSI HASIL PANEN")
print("===================================")

nama_petani = input("Nama Petani       : ")
nama_tanaman = input("Jenis Tanaman     : ")

luas_lahan = float(input("Luas Lahan (Ha)   : "))
curah_hujan = float(input("Curah Hujan (mm)  : "))
pupuk = float(input("Pupuk (Kg/Ha)     : "))
kualitas_tanah = float(input("Kualitas Tanah (1-10): "))

# Perhitungan estimasi produktivitas
produktivitas = (
    4 + (kualitas_tanah * 0.3)
    + (curah_hujan / 200)
    + (pupuk / 500)
)

hasil_panen = luas_lahan * produktivitas

print("\n========== HASIL ANALISIS ==========")
print("Nama Petani       :", nama_petani)
print("Jenis Tanaman     :", nama_tanaman)
print("Luas Lahan        :", luas_lahan, "Ha")
print("Estimasi Panen    :", round(hasil_panen, 2), "Ton")

if kualitas_tanah >= 8:
    print("Kondisi Tanah     : Sangat Baik")
elif kualitas_tanah >= 5:
    print("Kondisi Tanah     : Cukup Baik")
else:
    print("Kondisi Tanah     : Kurang Baik")

print("===================================")
print("Prediksi selesai!")
