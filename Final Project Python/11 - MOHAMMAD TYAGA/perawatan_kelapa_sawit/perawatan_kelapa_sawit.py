# ==============================================================================
# PROGRAM EDUKASI & SIMULASI PERAWATAN KELAPA SAWIT
# Panduan langkah demi langkah untuk merawat kebun kelapa sawit agar optimal.
# ==============================================================================

def tampilkan_header():
    print("=" * 60)
    print("PROGRAM EDUKASI & SIMULASI PERAWATAN KELAPA SAWIT")
    print("=" * 60)
    print("Panduan langkah demi langkah untuk merawat kebun kelapa sawit agar optimal.\n")


def tahap_pembersihan_lahan():
    print("[TAHAP 1] Pembersihan Lahan & Penyiangan Gulma")
    print("-> Melakukan piringan (weeding sekitar pangkal batang radius 1-2 meter).")
    print("-> Membersihkan jalur panen (path) dari semak belukar.")
    print("-> Tujuannya agar pemupukan efisien dan buah sawit mudah diangkut.")
    print("Status: Selesai dibersihkan.\n")


def tahap_pemupukan():
    print("[TAHAP 2] Pemupukan Tanaman (Fertilization)")
    print("-> Jenis pupuk utama: Urea, TSP/SP-36, MOP/KCL, dan Kieserite.")
    print("-> Waktu terbaik: Pada awal dan akhir musim hujan.")
    print("-> Cara aplikasi: Disebar merata di area piringan, jauh dari batang utama.")
    print("Status: Pupuk NPK dan Urea telah diaplikasikan.\n")


def tahap_pengendalian_hama():
    print("[TAHAP 3] Pengendalian Hama & Penyakit (Pest & Disease Control)")
    print("-> Hama umum: Ulat api, ulat kantong, dan kumbang tanduk (Oryctes rhinoceros).")
    print("-> Penyakit umum: Busuk pangkal batang (Ganoderma).")
    print("-> Tindakan: Monitoring secara berkala, pasang musuh alami atau pestisida jika parah.")
    print("Status: Monitoring rutin berjalan, tidak ada gejala serangan berat.\n")


def tahap_pruning():
    print("[TAHAP 4] Kastrasi & Sanitasi Pelepah (Pruning)")
    print("-" * 50)
    print("-> Memotong pelepah kering, sakit, atau pelepah yang menghalangi buah.")
    print("-> Menjaga sistem 'BMK' (Berat Minimal Kosong / Pelepah penopang buah).")
    print("-> Memudahkan proses panen dan sirkulasi udara di dalam kebun.")
    print("Status: Pelepah tidak produktif telah dipangkas.\n")


def tahap_panen():
    print("[TAHAP 5] Kriteria Matang Panen (Harvesting)")
    print("-> Pastikan buah sudah memenuhi kriteria 'brondolan' (ada beberapa buah lepas di tanah).")
    print("-> Gunakan alat egrek atau dodos yang tajam agar tidak merusak pelepah.")
    print("-> Segera angkut Tandan Buah Segar (TBS) ke pabrik dalam waktu < 24 jam.")
    print("Status: Siap untuk proses panen raya!\n")


def jalankan_simulasi():
    tampilkan_header()
    tahap_pembersihan_lahan()
    tahap_pemupukan()
    tahap_pengendalian_hama()
    tahap_pruning()
    tahap_panen()
    print("=" * 60)
    print("SEMUA TAHAPAN PERAWATAN KELAPA SAWIT SELESAI DIJALANKAN!")
    print("=" * 60)


if __name__ == "__main__":
    jalankan_simulasi()
