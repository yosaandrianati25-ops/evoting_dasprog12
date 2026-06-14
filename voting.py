import json

def load_data():
    with open("data/pemilih.json", "r") as f:
        pemilih = json.load(f)

    with open("data/calon.json", "r") as f:
        calon = json.load(f)

    return pemilih, calon


def save_data(pemilih, calon):
    with open("data/pemilih.json", "w") as f:
        json.dump(pemilih, f, indent=4)

    with open("data/calon.json", "w") as f:
        json.dump(calon, f, indent=4)


def lakukan_voting():
    pemilih, calon = load_data()

    id_pemilih = input("Masukkan ID Pemilih: ")

    data_pemilih = None

    for p in pemilih:
        if p["id"] == id_pemilih:
            data_pemilih = p

    if data_pemilih is None:
        print("ID Pemilih tidak ditemukan!")
        return

    if data_pemilih["sudah_memilih"]:
        print("Pemilih sudah memilih!")
        return

    print("\nDaftar Calon:")
    for c in calon:
        print(c["id"], "-", c["nama"])

    id_calon = input("Masukkan ID Calon: ")

    for c in calon:
        if c["id"] == id_calon:
            c["jumlah_suara"] += 1
            data_pemilih["sudah_memilih"] = True

            save_data(pemilih, calon)

            print("Voting berhasil!")
            return

    print("ID Calon tidak ditemukan!")