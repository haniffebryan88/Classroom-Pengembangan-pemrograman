# Membuktikan bahwa operator + pada string akan menggabungkan string, bukan menjumlahkan angka
angka_1 = '10'
angka_2 = '20'
print(angka_1 + angka_2)

# Program menghitung luas segitiga dengan F-strings

alas = float(input("Masukkan alas segitiga: "))
tinggi = float(input("Masukkan tinggi segitiga: "))
luas = 0.5 * alas * tinggi
print(f"Luas segitiga adalah: {luas}")

# Program pengecekan kelayakan membuat KTP

umur = int(input("Masukkan umur anda: "))
if umur >= 17:
    print("Anda sudah cukup umur untuk membuat KTP")
else:
    print("Anda belum cukup umur untuk membuat KTP")
