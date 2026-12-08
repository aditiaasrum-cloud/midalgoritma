
# Nama: ISI NAMA KAMU
# NIM: ISI NIM KAMU
# Soal 5 - Arsip Peserta Praktikum

# Data peserta awal
peserta_awal = ["Eko", "Fani", "Gilang"]

# Peserta baru
peserta_baru = "Hana"

# Nama file
nama_file = "peserta_praktikum.txt"

# Menulis data awal menggunakan mode w
with open(nama_file, "w", encoding="utf-8") as file:
    teks_awal = "\n".join(peserta_awal) + "\n"
    file.write(teks_awal)

# Menambahkan peserta baru menggunakan mode a
with open(nama_file, "a", encoding="utf-8") as file:
    file.write(peserta_baru + "\n")

# Membaca seluruh isi file menggunakan mode r
with open(nama_file, "r", encoding="utf-8") as file:
    isi_file = file.read()

# Menampilkan isi file
print("\n===== ARSIP PESERTA PRAKTIKUM =====")
print(isi_file, end="")
