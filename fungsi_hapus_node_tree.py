# Definisi struktur Node
class Node:
    def __init__(self, data):
        self.data = data
        self.kiri = None
        self.kanan = None

# Fungsi cari nilai terkecil
def cari_min(node):
    while node.kiri:
        node = node.kiri
    return node

# Fungsi hapus node
def hapus_node(akar, nilai):
    if akar is None:
        return akar

    # Cari posisi node
    if nilai < akar.data:
        akar.kiri = hapus_node(akar.kiri, nilai)
    elif nilai > akar.data:
        akar.kanan = hapus_node(akar.kanan, nilai)
    
    # Ketemu node yang akan dihapus
    else:
        # Kasus 1 atau 2: Tidak ada anak / satu anak
        if akar.kiri is None:
            return akar.kanan
        elif akar.kanan is None:
            return akar.kiri
        
        # Kasus 3: Ada dua anak
        pengganti = cari_min(akar.kanan)
        akar.data = pengganti.data
        akar.kanan = hapus_node(akar.kanan, pengganti.data)
    
    return akar

# Fungsi tampilkan urut
def tampilkan_urut(akar):
    if akar:
        tampilkan_urut(akar.kiri)
        print(akar.data, end=" ")
        tampilkan_urut(akar.kanan)

# --- Contoh Penggunaan ---
if __name__ == "__main__":
    # Buat pohon sederhana
    akar = Node(10)
    akar.kiri = Node(5)
    akar.kanan = Node(15)
    akar.kiri.kanan = Node(7)

    print("Sebelum hapus:")
    tampilkan_urut(akar)

    akar = hapus_node(akar, 10) # Hapus akar

    print("\nSesudah hapus 10:")
    tampilkan_urut(akar)
