# 1. Membuat program menghitung BMI =======================================================

berat = float(input("Masukan berat badan (kg): "))
tinggi = float(input("Masukan tinggi badan (cm):"))

# mengubah tinggi dari cm ke m
tinggi = tinggi / 100

#menghitung BMI
bmi = berat / (tinggi * tinggi)
print("Nilai BMI: ", round(bmi, 2))

if bmi < 18.5:
    print("kategori: kurus")
elif bmi < 25:
    print("kategori: normal")
elif bmi < 30:
    print("kategori: gemuk (overweight)")
else:
    print("kategori: obesitas")

# 2. Program  harga tiket bioskop =========================================================

umur = int(input("Masukan Umur: "))
hari = input("Masukan hari: ").lower()

harga = 50000

# Diskon untuk anak-anak dan lansia
if umur < 12 or umur > 60:
    harga = harga * 0.5

# biaya tambahan saat akhir pekan 
if hari == "sabtu" or hari == "minggu":
    harga = harga + 15000

print("\n""===============================")
print("        TIKET BIOSKOP          ")
print("===============================")
print("Umur: ", umur)
print("Hari: ", hari)
print("Total pembayaran: Rp", int(harga))
