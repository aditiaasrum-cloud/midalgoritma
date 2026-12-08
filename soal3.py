
# Nama: ISI NAMA KAMU
# NIM: ISI NIM KAMU
# Soal 3 - Rekap Nilai Praktikum

# Data mahasiswa
data = [
    ("Ayu", 80, 90),
    ("Budi", 75, 85),
    ("Citra", 90, 88)
]

# Variabel untuk menyimpan total
total = 0

# Menampilkan judul tabel
print("\n========== REKAP NILAI PRAKTIKUM ==========")
print(f"{'Nama':<12}{'Tugas':>10}{'Kuis':>10}{'Nilai Akhir':>15}")
print("-" * 47)

# Memproses data menggunakan satu loop
for nama, tugas, kuis in data:

    # Menghitung nilai akhir
    akhir = (0.60 * tugas) + (0.40 * kuis)

    # Menambahkan nilai ke total
    total = total + akhir

    # Menampilkan hasil mahasiswa
    print(f"{nama:<12}{tugas:>10}{kuis:>10}{akhir:>15.2f}")

# Menghitung rata-rata kelas
rata = total / len(data)

# Menampilkan rata-rata
print("-" * 47)
print(f"{'Rata-rata':<32}{rata:>15.2f}")