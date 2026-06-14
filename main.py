from modul.voting import lakukan_voting
from modul.statistik import tampilkan_hasil, tampilkan_statistik

while True:

    print("\n=== E-VOTING MAHASISWA ===")
    print("1. Voting")
    print("2. Hasil Sementara")
    print("3. Statistik")
    print("4. Keluar")

    pilih = input("Pilih menu: ")

    if pilih == "1":
        lakukan_voting()

    elif pilih == "2":
        tampilkan_hasil()

    elif pilih == "3":
        tampilkan_statistik()

    elif pilih == "4":
        print("Program selesai")
        break

    else:
        print("Menu tidak tersedia")