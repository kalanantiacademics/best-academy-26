
import random
import time
from datetime import datetime

class SmartAgriculture:
    def __init__(self):
        self.nama_tanaman = "Padi"

    def baca_sensor(self):
        kelembapan = random.randint(10, 100)
        suhu = random.randint(20, 40)
        return kelembapan, suhu

    def analisis_tanaman(self, kelembapan, suhu):
        print("\n===== ANALISIS PERTANIAN =====")

        print("Nama Tanaman :", self.nama_tanaman)
        print("Kelembapan   :", kelembapan, "%")
        print("Suhu Udara   :", suhu, "°C")

        if kelembapan < 40:
            print("Status Tanah : KERING")
            print("Rekomendasi  : Segera lakukan penyiraman")

        elif kelembapan <= 70:
            print("Status Tanah : NORMAL")
            print("Rekomendasi  : Kelembapan cukup")

        else:
            print("Status Tanah : BASAH")
            print("Rekomendasi  : Kurangi penyiraman")

        if suhu > 35:
            print("Peringatan   : Suhu terlalu tinggi!")
        elif suhu < 22:
            print("Peringatan   : Suhu terlalu rendah!")
        else:
            print("Suhu         : Normal")

    def jalankan(self):
        while True:
            kelembapan, suhu = self.baca_sensor()

            print("\nWaktu:", datetime.now())
            self.analisis_tanaman(kelembapan, suhu)

            print("\nMenunggu pembacaan berikutnya...")
            time.sleep(3)


# Program utama
if __name__ == "__main__":
    sistem = SmartAgriculture()
    sistem.jalankan()
