
# 1. Membuat Pencatat Log (mode append)
while True:
    pesan = input("Masukkan pesan (ketik 'keluar' untuk berhenti): ")
    if pesan.lower() == "x":
        print("Program berhenti.")
        break
    with open("log_harian.txt", "a") as file:
        file.write(pesan + "\n")
    print("Pesan berhasil disimpan!")

# 2. Membaca dan menganalisis file (Mode read)
with open("log_harian.txt", "r") as file:
    isi = file.readlines()
    jumlah_baris = len(isi)
    print("Total catatan yang ada di dalam file ini adalah:", jumlah_baris, "baris.")

# 3. Simulasi database dengan CSV
import csv
daftar_buku = []
while True:
    print("\n=== INPUT DATA BUKU ===")
    judul = input("Masukkan Judul Buku: ")
    penulis = input("Masukkan Nama Penulis: ")
    tahun = input("Masukkan Tahun Terbit: ")
    buku = {
        "Judul Buku": judul,
        "Penulis": penulis,
        "Tahun Terbit": tahun
    }
    daftar_buku.append(buku)
    lanjut = input("Tambah buku lagi? (y/n): ")
    if lanjut.lower() != "y":
        break
with open("perpustakaan.csv", "w", newline="", encoding="utf-8") as file:
    kolom = ["Judul Buku", "Penulis", "Tahun Terbit"]
    writer = csv.DictWriter(file, fieldnames=kolom)
    writer.writeheader()
    writer.writerows(daftar_buku)
print("\nData buku berhasil disimpan ke perpustakaan.csv!")