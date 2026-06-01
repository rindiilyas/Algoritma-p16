class Node:
    def __init__(self, data):
        self.data = data
        self.kiri = None
        self.kanan = None

# --- Fungsi Dasar ---
def tambah(akar, nilai):
    if akar is None:
        return Node(nilai)
    if nilai < akar.data:
        akar.kiri = tambah(akar.kiri, nilai)
    else:
        akar.kanan = tambah(akar.kanan, nilai)
    return akar

def cari_min(node):
    while node.kiri:
        node = node.kiri
    return node

def hapus(akar, nilai):
    if akar is None:
        return akar
    if nilai < akar.data:
        akar.kiri = hapus(akar.kiri, nilai)
    elif nilai > akar.data:
        akar.kanan = hapus(akar.kanan, nilai)
    else:
        if akar.kiri is None: return akar.kanan
        if akar.kanan is None: return akar.kiri
        temp = cari_min(akar.kanan)
        akar.data = temp.data
        akar.kanan = hapus(akar.kanan, temp.data)
    return akar

def tampilkan(akar):
    if akar:
        tampilkan(akar.kiri)
        print(akar.data, end=" ")
        tampilkan(akar.kanan)

# --- Program Menu ---
if __name__ == "__main__":
    akar = None
    while True:
        print("\n==== MENU TREE ====")
        print("1. Tambah Data")
        print("2. Hapus Hapus")
        print("3. Lihat Data")
        print("4. Keluar")

        pilih = int(input("Pilih: "))

        if pilih == 1:
            n = int(input("Masuk angka: "))
            akar = tambah(akar, n)
            print("Berhasil ditambah!")

        elif pilih == 2:
            n = int(input("Angka yg dihapus: "))
            akar = hapus(akar, n)
            print("Berhasil dihapus (jika ada)!")

        elif pilih == 3:
            print("Data : ", end="")
            tampilkan(akar)
            print()

        elif pilih == 4:
            print("Selesai.")
            break

        else:
            print("Pilihan salah!")