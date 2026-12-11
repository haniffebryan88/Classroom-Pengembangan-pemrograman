# 1. Membuat deret angka genap dengan for loop ==============================

batas = int(input("Masukan batas angka: "))
print("Deret angka genap:")
for angka in range(2, batas + 1, 2):
    print(angka)

# 2. Membuat game tebak angka ===============================================

Angka_rahasia = 86
while True:
    tebakan = int(input("Tebak angka rahasia (1-100): "))
    if tebakan == Angka_rahasia:
        print("wihh bener njir.")
        break
    else:
        print("Yahahaha salah.")

# 3. Membuat pola segitiga siku siku dengan nested loop ======================

tinggi = 5 
for baris in range(1, tinggi + 1):
    for kolom in range(1, baris + 1):
        print("*", end="")
    print()