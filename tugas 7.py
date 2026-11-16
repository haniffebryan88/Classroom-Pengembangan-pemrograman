
# 7. Membuat fungsi matetmatika (Return value)
def hitung_diskon(harga_awal, persentase_diskon):
    diskon = harga_awal * persentase_diskon / 100
    harga_akhir = harga_awal - diskon 
    return harga_akhir
hasil = hitung_diskon(100000, 20)
print("Harga setelah diskon:", hasil)

#--------------------------------------------------------------------------

# 8. Konsep scope (Variabel global vs lokal)
# Variabel global
nama = "Hanif"
def tampilkan():
    print(nama)

tampilkan()

# Variabel lokal
def belajar():
    bahasa = "Python"
    print(bahasa)

belajar()