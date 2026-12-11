# 1. Simulasi Mesin ATM =====================================================

saldo = 1000000
try:
    print("========== ATM Sederhana ==========")
    print(f"Saldo anda: Rp{saldo:,}")

    nominal = int(input("Masukan nominal penarikan: Rp"))
    if nominal <= 0:
        raise ValueError("Nominal Penarikan Harus Lebih Dari 0!")
    elif nominal % 50000 != 0:
        raise ValueError("Penarikan harus kelipatan Rp 50.000!")
    elif nominal > saldo:
         raise ValueError("Saldo anda tidak mencukupi!")
    else:
        saldo -= nominal
        print("\nTransaksi berhasil")
        print(f"Jumlah penarikan: Rp{nominal:,}")
        print(f"Sisa saldo: Rp{saldo:,}")

except ValueError as e:
    print(f"\nTransaksi gagal: {e}")

finally:
    print("\nSesi transaksi selesai. Silahkan ambil kartu anda.")

# 2. Pelacakan Bug dengan Modul Logging=====================================

import logging
logging.basicConfig(level=logging.DEBUG, format='%(levelname)s: %(message)s')

# KODE SEBELUM DIPERBAIKI (Terdapat Bug)
def hitung_rata_rata(daftar_nilai):
    total = 0

    # Bug: Perulangan dimulai dari indeks 1 sehingga nilai pertama terlewat.
    for i in range(1, len(daftar_nilai)):
        logging.debug(f"Menambahkan nilai indeks ke-{i}: {daftar_nilai[i]}")
        total += daftar_nilai[i]

    return total / len(daftar_nilai)


daftar_nilai = [80, 90, 100]
hasil = hitung_rata_rata(daftar_nilai)

print("Daftar nilai:", daftar_nilai)
print("Rata-rata sebelum diperbaiki:", hasil)


# KODE SETELAH DIPERBAIKI
def hitung_rata_rata(daftar_nilai):
    total = 0

    # Perbaikan: Perulangan dimulai dari indeks 0 agar semua nilai dihitung.
    for i in range(0, len(daftar_nilai)):
        logging.debug(f"Menambahkan nilai indeks ke-{i}: {daftar_nilai[i]}")
        total += daftar_nilai[i]

    return total / len(daftar_nilai)


hasil = hitung_rata_rata(daftar_nilai)

print("Rata-rata setelah diperbaiki:", hasil)
# 3. Pengujian Fungsi Kelulusan (assert & Test Case Table) ==================

def tentukan_kelulusan(nilai_ujian, persentase_hadir):
    if nilai_ujian >= 70 and persentase_hadir >= 75:
        return "LULUS"
    else:
        return "TIDAK LULUS"

# Pengujian menggunakan assert
assert tentukan_kelulusan(80, 90) == "LULUS"
assert tentukan_kelulusan(60, 90) == "TIDAK LULUS"
assert tentukan_kelulusan(80, 60) == "TIDAK LULUS"
assert tentukan_kelulusan(70, 75) == "LULUS"
assert tentukan_kelulusan(69, 75) == "TIDAK LULUS"

print("Semua pengujian berhasil!")