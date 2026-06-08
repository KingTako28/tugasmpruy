data_mahasiswa = []

def tambah_mahasiswa():
    nim = input("Masukkan NIM: ")
    nama = input("Masukkan Nama: ")
    prodi = input("Masukkan Program Studi: ")

    mahasiswa = {
        "nim": nim,
        "nama": nama,
        "prodi": prodi
    }

    data_mahasiswa.append(mahasiswa)
    print("\nData mahasiswa berhasil ditambahkan!\n")

def tampilkan_mahasiswa():
    if len(data_mahasiswa) == 0:
        print("\nBelum ada data mahasiswa.\n")
        return

    print("\n=== DAFTAR MAHASISWA ===")
    for i, mhs in enumerate(data_mahasiswa, start=1):
        print(f"{i}. NIM   : {mhs['nim']}")
        print(f"   Nama  : {mhs['nama']}")
        print(f"   Prodi : {mhs['prodi']}")
        print("-" * 25)
    print()

def cari_mahasiswa():
    if len(data_mahasiswa) == 0:
        print("\nData mahasiswa masih kosong.\n")
        return

    cari_nim = input("Masukkan NIM yang dicari: ")

    ditemukan = False

    for mhs in data_mahasiswa:
        if mhs["nim"] == cari_nim:
            print("\nData Mahasiswa Ditemukan")
            print(f"NIM   : {mhs['nim']}")
            print(f"Nama  : {mhs['nama']}")
            print(f"Prodi : {mhs['prodi']}")
            ditemukan = True
            break

    if not ditemukan:
        print("\nData mahasiswa tidak ditemukan.\n")

while True:
    print("=== MENU DATA MAHASISWA ===")
    print("1. Tambah Mahasiswa")
    print("2. Tampilkan Mahasiswa")
    print("3. Cari Mahasiswa (Searching)")
    print("4. Keluar")

    pilihan = input("Pilih menu (1-4): ")

    if pilihan == "1":
        tambah_mahasiswa()
    elif pilihan == "2":
        tampilkan_mahasiswa()
    elif pilihan == "3":
        cari_mahasiswa()
    elif pilihan == "4":
        print("Program selesai.")
        break
    else:
        print("Pilihan tidak valid!\n")