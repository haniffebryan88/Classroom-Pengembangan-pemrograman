# 1. Buku perpustakaan ===================================================================

# CLASS DAN CONSTRUCTOR.
class Buku:
    kategori_umum = 'Koleksi Perpustakaan'

    def __init__(self, kode_buku, judul, penulis, status_dipinjam=False):
        self.kode_buku = kode_buku
        self.judul = judul
        self.penulis = penulis
        self.status_dipinjam = status_dipinjam  

    def pinjam_buku(self):
       if not self.status_dipinjam:
           self.status_dipinjam = True
           print(f"Buku {self.judul} berhasil dipinjam.")
       else:
           print(f"Maaf, Buku {self.judul} sedang dipinjam orang lain.")

    def kembalikan_buku(self):
        self.status_dipinjam = False
        print(f"Buku {self.judul} berhasil dikembalikan.")

# INSTANSI 2 OBJEK
buku1 = Buku("BK001", "Python Dasar", "Andi")
buku2 = Buku("BK002", "Pemrograman OOP", "Budi")

# SIMULASI PEMINJAMAN
buku1.pinjam_buku()
buku1.pinjam_buku()

buku2.pinjam_buku()

# SIMULASI PENGEMBALIAN
buku1.kembalikan_buku()
buku1.pinjam_buku()

# 2. Simulasi Sistem Keranjang Belanja ===================================================

# CLASS PRODUK
class Produk:
    def __init__(self, nama, harga, stok):
        self.nama = nama
        self.harga = harga
        self.stok = stok
    def kurangi_stok(self, jumlah):
        self.stok -= jumlah

# CLASS KERANJANG BELANJA
class KeranjangBelanja:
    def __init__(self):
        self.daftar_item = []

    # MENAMBAH KERANJANG BELANJA
    def tambah_produk(self, produk, jumlah):
        if produk.stok >= jumlah:
            produk.kurangi_stok(jumlah)
            self.daftar_item.append((produk, jumlah))
            print(f"{produk.nama} berhasil ditambahkan ke keranjang.")
        else:
            print(f"Stok {produk.nama} tidak mencukupi.")

# MENGHITUNG TOTAL
    def hitung_total(self):
        total = 0
        for produk, jumlah in self.daftar_item:
            total += produk.harga * jumlah
        return total

# 3. Jawaban ============================================================================

"""
1. self digunakan untuk menunjukkan objek yang sedang menjalankan method.
   Dengan self, method bisa mengakses variabel atau method lain yang dimiliki
   objek tersebut. Jika self dihapus lalu method dipanggil melalui objek,
   maka akan terjadi TypeError karena Python mengirimkan objek secara otomatis,
   tetapi method tidak memiliki parameter untuk menerimanya.

2. Variabel yang ditulis menggunakan self di dalam __init__ akan dimiliki
   oleh masing-masing objek, sehingga nilainya bisa berbeda antara satu
   objek dengan objek lainnya. Sedangkan variabel yang ditulis langsung
   di bawah class tanpa self akan menjadi variabel class yang digunakan
   bersama oleh semua objek dari class tersebut.
"""