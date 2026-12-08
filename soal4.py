
# Nama: ISI NAMA KAMU
# NIM: ISI NIM KAMU
# Soal 4 - Antrean Konsultasi Mahasiswa

# Data antrean awal
antrean = ["Fani", "Gilang", "Hana"]

# Nama mahasiswa baru
nama_baru = "Indra"

# Nama mahasiswa prioritas
nama_prioritas = "Joko"

# Menambahkan mahasiswa ke belakang
antrean.append(nama_baru)

# Menambahkan mahasiswa prioritas ke depan
antrean.insert(0, nama_prioritas)

# Melayani mahasiswa pertama
dilayani = antrean.pop(0)

# Menghitung jumlah mahasiswa tersisa
jumlah = len(antrean)

# Mengambil dua nama terdepan
dua_terdepan = antrean[:2]

# Menampilkan hasil
print("\n===== ANTREAN KONSULTASI =====")
print("Mahasiswa dilayani :", dilayani)
print("Sisa antrean       :", antrean)
print("Jumlah tersisa     :", jumlah)
print("Dua nama terdepan  :", dua_terdepan)