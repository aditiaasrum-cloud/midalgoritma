
# Nama: ISI NAMA KAMU
# NIM: ISI NIM KAMU
# Soal 2 - Nota Pembelian Paket Praktikum

# Data produk dalam tuple
produk = ("Paket Kabel", 25000)

# Memasukkan jumlah pembelian
jumlah = int(input("Masukkan jumlah pembelian: "))

# Mengambil data produk
nama_produk = produk[0]
harga = produk[1]

# Menghitung subtotal
subtotal = harga * jumlah

# Menghitung diskon menggunakan if-else
if subtotal >= 150000:
    diskon = 0.10 * subtotal
else:
    diskon = 0

# Menghitung total pembayaran
bayar = subtotal - diskon

# Menampilkan nota
print("\n========== NOTA PEMBELIAN ==========")
print(f"{'Nama Paket':<18}: {nama_produk}")
print(f"{'Jumlah':<18}: {jumlah:>10}")
print(f"{'Harga':<18}: Rp{harga:>12,.2f}")
print(f"{'Subtotal':<18}: Rp{subtotal:>12,.2f}")
print(f"{'Diskon':<18}: Rp{diskon:>12,.2f}")
print(f"{'Total Bayar':<18}: Rp{bayar:>12,.2f}")
print("====================================")