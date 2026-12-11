# NO. 1 Hierarki kelas kendaraan (inheritance dan overriding) ========================================

# Parent Class
class Kendaraan:
    def __init__(self, merk, tahun, harga_dasar):
        self.merk = merk
        self.tahun = tahun
        self.harga_dasar = harga_dasar

    def hitung_pajak(self):
        return self.harga_dasar * 0.02

# Child class mobil
class Mobil(Kendaraan):
    def __init__(self, merk, tahun, harga_dasar, kapasitas_mesin):
        super().__init__(merk, tahun, harga_dasar)
        self.kapasitas_mesin = kapasitas_mesin

    def hitung_pajak(self):
        if self.kapasitas_mesin > 2000:
            return self.harga_dasar * 0.05
        else:
            return self.harga_dasar * 0.03

# Child class motor
class Motor(Kendaraan):
    def __init__(self, merk, tahun, harga_dasar, jenis_motor):
        super().__init__(merk, tahun, harga_dasar)
        self.jenis_motor = jenis_motor
    
    def hitung_pajak(self):
        return self.harga_dasar * 0.015

# Objek Mobil
mobil1 = Mobil("Toyota Hilux", 2022, 300000000, 2400)
mobil2 = Mobil("Honda Civic", 2018, 289000000, 1800)
mobil3 = Mobil("Honda Brio", 2020, 178000000, 1200)

# Objek Motor
motor1 = Motor("Honda Beat", 2023, 18000000, "Matic")
motor2 = Motor("Honda CBR 250RR", 2025, 69000000, "Sport")

# Menampilkan data mobil
print("================ DATA MOBIL ===============")

for mobil in [mobil1, mobil2, mobil3]:
    print("\nMerk            :", mobil.merk)
    print("Tahun           :", mobil.tahun)
    print(f"Harga           : Rp {mobil.harga_dasar:,.0f}".replace(",", "."))
    print("Kapasitas Mesin :", mobil.kapasitas_mesin, "CC")
    print(f"Pajak           : Rp {mobil.hitung_pajak():,.0f}".replace(",", "."))
    print("\n")

# Menampilkan data motor
print("=============== DATA MOTOR =================")

for motor in [motor1, motor2]:
    print("\nMerk            :", motor.merk)
    print("Tahun           :", motor.tahun)
    print(f"Harga           : Rp {motor.harga_dasar:,.0f}".replace(",", "."))
    print("Jenis Motor     :", motor.jenis_motor)
    print(f"Pajak           : Rp {motor.hitung_pajak():,.0f}".replace(",", "."))

print("\n")
print("\n")
print("\n")

# NO.2 Perlindungan Data Nilai Akademik (Enkapsulasi Private) =====================================

class NilaiMahasiswa:
    def __init__(self, nama):
        self.nama = nama
        self.__nilai_akhir = 0

    def get_nilai_akhir(self):
        return self.__nilai_akhir

    def set_nilai_akhir(self, nilai_baru):
        if 0 <= nilai_baru <= 100:
            self.__nilai_akhir = nilai_baru
            print("Nilai Berhasil Diperbarui.")
        else:
            print("Error : Nilai Harus Berada diantara 0 Sampai 100.")

mahasiswa1 = NilaiMahasiswa("Bambang Kenalpot")
mahasiswa2 = NilaiMahasiswa("Budi Pamungkas Rambut")

print("============== DATA NILAI MAHASISWA ================")

print("\nNama         : ", mahasiswa1.nama)
print("Nilai Awal   : ", mahasiswa1.get_nilai_akhir())
print("\nMengubah nilai menjadi 80")
mahasiswa1.set_nilai_akhir(80)
print("Nilai Akhir : ", mahasiswa1.get_nilai_akhir())
print("\nMencoba mengubah nilai menjadi 120")
mahasiswa1.set_nilai_akhir(120)
print("Nilai Akhir : ", mahasiswa1.get_nilai_akhir())

print("\n\nNama         : ", mahasiswa2.nama)
print("Nilai Awal   : ", mahasiswa2.get_nilai_akhir())
print("\nMengubah nilai menjadi 90")
mahasiswa2.set_nilai_akhir(90)
print("Nilai Akhir : ", mahasiswa2.get_nilai_akhir())
print("\nMencoba mengubah nilai menjadi 130")
mahasiswa2.set_nilai_akhir(130)
print("Nilai Akhir : ", mahasiswa2.get_nilai_akhir())

# NO.3 Simulasi Sistem Pembayaran Polimorfik (Polymorphism Dasar) ====================================

# Class Pembayaran Tunai
class PembayaranTunai:
    def proses_bayar(self, total_tagihan):
        biaya_admin = 0
        total_bayar = total_tagihan + biaya_admin

        print("Metode Pembayaran : Tunai")
        print(f"Biaya Admin       : Rp {biaya_admin:,.0f}".replace(",", "."))
        print(f"Total Pembayaran  : Rp {total_bayar:,.0f}".replace(",", "."))


# Class Pembayaran QRIS
class PembayaranQRIS:
    def proses_bayar(self, total_tagihan):
        biaya_admin = 1000
        total_bayar = total_tagihan + biaya_admin

        print("Metode Pembayaran : QRIS")
        print(f"Biaya Admin       : Rp {biaya_admin:,.0f}".replace(",", "."))
        print(f"Total Pembayaran  : Rp {total_bayar:,.0f}".replace(",", "."))


# Class Pembayaran Kartu Kredit
class PembayaranKartuKredit:
    def proses_bayar(self, total_tagihan):
        biaya_admin = total_tagihan * 0.02
        total_bayar = total_tagihan + biaya_admin

        print("Metode Pembayaran : Kartu Kredit")
        print(f"Biaya Admin       : Rp {biaya_admin:,.0f}".replace(",", "."))
        print(f"Total Pembayaran  : Rp {total_bayar:,.0f}".replace(",", "."))


# Membuat objek pembayaran
tunai = PembayaranTunai()
qris = PembayaranQRIS()
kartu_kredit = PembayaranKartuKredit()

# Menyimpan objek dalam List
daftar_pembayaran = [tunai, qris, kartu_kredit]

# Memproses pembayaran menggunakan For Loop
total_tagihan = 250000

print("\n")
print("========== SIMULASI SISTEM PEMBAYARAN ==========")

for pembayaran in daftar_pembayaran:
    print("\n--------------------------------")
    pembayaran.proses_bayar(total_tagihan)