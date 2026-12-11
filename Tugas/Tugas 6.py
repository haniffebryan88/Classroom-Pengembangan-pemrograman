# 1. Manipulasi list data mahasiswa ============================================

daftar_nilai = [80, 90, 75, 60, 85]
print(daftar_nilai[2])

daftar_nilai.append(95)
daftar_nilai.insert(2, 70)
daftar_nilai.remove(60)

# 2. Perbedan list dan tuple ===================================================

# LIST (Datanya bisa diubah (menggunakan []) ) atau disebut mutable
buah = ["apel", "jeruk", "pisang"]
buah[0] = "salak"
print(buah)

# TUPLE (Datanya tidak bisa diubah [menggunakan ()] ) atau disebut immutable
buah = ("mangga", "durian", "semangka")
# buah[1] = "alpukat"
print(buah)
# maka hasilnya akan error, karena tuple tidak bisa diubah

# 3. Sistem biodata dengan dictionary ==========================================

biodata = {}
biodata["nama"] = input("Masukan nama: ")
biodata["umur"] = input("Masukan umur: ")
biodata["kota"] = input("Masukan kota: ")

print("\n=======Biodata========")
print(biodata)

# 4. Mencari anggota bersama (irisan set) ======================================

basket = {'ari', 'bidiono', 'ipul', 'hihu'}
futsal = {'ipul', 'mesi', 'mbape', 'hihu'}

bersama = basket.intersection(futsal)
# atau bisa juga (bersama = basket & futsal)

print("Mahasiswa yang mengikuti kedua olahraga: ")
print(bersama)
