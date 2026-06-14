import json

def tampilkan_hasil():

    with open("data/calon.json", "r") as f:
        calon = json.load(f)

    print("\n=== HASIL SEMENTARA ===")

    for c in calon:
        print(c["nama"], "-", c["jumlah_suara"], "suara")


def tampilkan_statistik():

    with open("data/pemilih.json", "r") as f:
        pemilih = json.load(f)

    with open("data/calon.json", "r") as f:
        calon = json.load(f)

    total = len(pemilih)

    sudah_memilih = 0

    for p in pemilih:
        if p["sudah_memilih"]:
            sudah_memilih += 1

    persentase = (sudah_memilih / total) * 100

    pemenang = max(calon, key=lambda x: x["jumlah_suara"])

    print("\n=== STATISTIK PEMILU ===")
    print("Total Pemilih:", total)
    print("Sudah Memilih:", sudah_memilih)
    print("Partisipasi:", round(persentase, 2), "%")
    print("Suara Terbanyak:", pemenang["nama"])