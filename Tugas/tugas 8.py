# 1. Pembersihan dan standarisasi data
nama = " aNDi SUsaNTo "
nama_bersih = nama.strip().title()
print(nama_bersih)

# 2. Membuat struk belanja kasir (F-string)
nama_barang = "Laptop Gaming"
harga = 15500000
pajak = 0.11
print(f"Nama barang: {nama_barang}: Total harga setelah pajak: {harga *(1 + pajak):,.2f}")

# 3. Mengekstraka alamat email (regex)
import re
data_bocor = "Terdapat kebocoran kontak. Hubungi direktur@kampus.ac.id, atau dosen_rpl@gamil.com, atau ke admin123@.org segera."
email = re.findall(r'[\w.]+@[\w.]+', data_bocor)
print(email)
