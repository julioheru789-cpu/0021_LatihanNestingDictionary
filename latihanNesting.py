import datetime
import os
import random
import string

buku_template = {
    "judul": "judul",
    "penulis": "penulis",
    "tahun_terbit": 0,
    "tanggal_terakhir_pinjam": datetime.datetime(1111, 1, 1),
    "status": "TERSEDIA",
}

data_buku = {}

while True:

    print(f"\n{'SISTEM MANAJEMEN PERPUSTAKAAN':^40}")
    print("=" * 40)

    buku = dict.fromkeys(buku_template.keys())
    buku["judul"] = input("Judul Buku       : ").strip()
    buku["penulis"] = input("Penulis          : ").strip()
    buku["tahun_terbit"] = int(input("Tahun Terbit     : "))

    tahun_pinjam = int(input("Tahun Terakhir Pinjam (YYYY) : "))
    bulan_pinjam = int(input("Bulan Terakhir Pinjam (1-12) : "))
    tanggal_pinjam = int(input("Tanggal Terakhir Pinjam (1-31): "))
    buku["tanggal_terakhir_pinjam"] = datetime.datetime(
        tahun_pinjam, bulan_pinjam, tanggal_pinjam
    )

    while True:
        status_input = input("Status (TERSEDIA / TIDAK): ").strip().upper()
        if status_input in ("TERSEDIA", "TIDAK"):
            buku["status"] = status_input
            break
        print("Input tidak valid. Masukkan 'TERSEDIA' atau 'TIDAK'.")

    while True:
        key = "".join(random.choice(string.ascii_uppercase) for _ in range(6))
        if key not in data_buku:
            break

    data_buku[key] = buku

    print(
        f"\n{'KEYS':<8} {'JUDUL BUKU':<25} {'PENULIS':<20} "
        f"{'TAHUN TERBIT':<12} {'TGL TERAKHIR PINJAM':<19} {'STATUS':<10}"
    )
    print("-" * 100)

    for k, detail in data_buku.items():
        judul = detail["judul"]
        penulis = detail["penulis"]
        tahun = detail["tahun_terbit"]
        tgl_pinjam = detail["tanggal_terakhir_pinjam"].strftime("%d-%m-%Y")
        status = detail["status"]

        print(
            f"{k:<8} {judul:<25} {penulis:<20} "
            f"{tahun:<12} {tgl_pinjam:<19} {status:<10}"
        )

    lanjut = input("\nTambah buku lagi? (y/n): ").strip().lower()
    if lanjut == "n":
        break

print("\nProgram selesai. Terima kasih.")