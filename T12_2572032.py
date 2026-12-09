## Definisi Kelas ##
## Definisi Kelas BSTNode & BinarySearchTree
## Nama: Khresna Mulia Putra (Khresmupu)
## NRP: 2572032

## Kelas BSTNode ##
# info  : kunci / nilai simpul ini (integer)
# right : reference ke simpul anak kanan == 
#           jawaban "ya" (BSTNode)
# left  : reference ke simpul anak kiri == 
#           jawaban "tidak" (BSTNode)
# teks  : pertanyaan atau respon chatbot (string)
class BSTNode:
    def __init__(self, info,teks):
        self.right = None
        self.left = None
        self.info = info
        self.teks = teks
## Kelas BinarySearchTree ##
# root : node akar (BSTNode)
class BinarySearchTree:
    def __init__(self):
        self.root = None
    def isempty(self):
        return self.root == None
    # Kamus Data insert
    # info : nilai node yang dimasukkan (integer)
    # teks : pertanyaan atau respon chatbot 
    #       (string)
    def insert(self, info, teks):
        self.root = self._recinsert(self.root, info, teks)
    # Kamus Data _recinsert
    # r    : pointernode saat ini dalam rekursi 
    #       (BSTNode)
    # info : nilai node yang dimasukkan (integer)
    # teks : pertanyaan atau respon chatbot 
    #       (string)
    def _recinsert(self, r, info, teks):
        if r is None:
            r = BSTNode(info, teks)
        elif info < r.info:
            r.left = self._recinsert(r.left, info, teks)
        elif info > r.info:
            r.right = self._recinsert(r.right, info, teks)
        return r
    # Kamus Data searchNode
    # info : nilai node yang dicari (integer)
    def searchNode(self, info):
        return self._recsearch(self.root, info)
    # Kamus Data _recsearch
    # node : pointer node saat ini dalam pencarian 
    #         (BSTNode)
    # info : nilai node yang dicari (integer)
    def _recsearch(self, node, info):
        if node is None:
            return None
        if info == node.info:
            return node
        elif info < node.info:
            return self._recsearch(node.left, info)
        else:
            return self._recsearch(node.right, info)

    # Kamus Data remove
    # info   : nilai node yang ingin dihapus (integer)
    # target : hasil pencarian node target pada tree (BSTNode)
    def remove(self, info):
        if self.isempty():
            print("Tree masih kosong, node tidak dapat dihapus.")
            return False
        target = self.searchNode(info)
        if target is None:
            print(f"Node dengan nilai {info} tidak ditemukan sehingga tidak dapat dihapus.")
            return False
        if target.left is not None or target.right is not None:
            print(f"Node dengan nilai {info} ditemukan, tetapi tidak dapat dihapus karena memiliki child.")
            return False
        print(f"Node dengan nilai {info} ditemukan dan dapat dihapus.")
        self.root = self._recremove(self.root, info)
        return True
    # Kamus Data _recremove
    # r         : pointer node saat ini dalam proses hapus 
    #           (BSTNode)
    # info      : nilai node yang ingin dihapus (integer)
    # pengganti : node successor terkecil di subtree kanan 
    #               saat node punya 2 anak (BSTNode)
    def _recremove(self, r, info):
        if r is None:
            return None
        if info < r.info:
            r.left = self._recremove(r.left, info)
        elif info > r.info:
            r.right = self._recremove(r.right, info)
        else:
            if r.left is None:
                return r.right
            elif r.right is None:
                return r.left
            pengganti = self._minchild(r.right)
            r.info = pengganti.info
            r.teks = pengganti.teks
            r.right = self._recremove(r.right, pengganti.info)
        return r
    # Kamus Data _minchild
    # node : root subtree kanan yang dicari nilai terkecil
    #       (BSTNode)
    # p    : pointer bantu penelusuran anak kiri (BSTNode)
    def _minchild(self, node):
        p = node
        while p.left is not None:
            p = p.left
        return p
    def tranversalpreOrder(self):
        if self.isempty():
            print("Tree masih kosong.")
        else:
            print("tranversalPreOrder:")
            self.preorder(self.root)
    # Kamus Data preorder
    # node : lst node (BSTNode)
    def preorder(self, node):
        if node is not None:
            print(f"  [{node.info}] {node.teks}")
            self.preorder(node.left)
            self.preorder(node.right)
    def Chat(self):
        if self.isempty():
            print("Tree masih kosong.")
        else:
            self._recChat(self.root)
    # Kamus Data:
    # node  : posisi node pertanyaan(BSTNode)
    # jawab : input jawaban(string)
    def _recChat(self, node):
        if node is None:
            print("Tidak ada lanjutan untuk jawaban tersebut.")
            return
        print(f"marnat bot: {node.teks}")
        if node.left is None and node.right is None:
            return
        jawab = input("Jawab (ya/no): ")
        if jawab == "ya" or jawab == "Ya" or jawab == "YA":
            self._recChat(node.right)
        elif jawab == "no" or jawab == "No" or jawab == "NO":
            self._recChat(node.left)
        else:
            print("Input harus 'ya' atau 'no'.")
            self._recChat(node)
## Program Utama ##
# Kamus Data main
# bst   : objek pohon pencarian biner (BinarySearchTree)
# pilih : pilihan  pengguna (integer)
# nilai : nilai node (integer)
# teks  : teks pertanyaan atau respon chatbot yang dimasukkan (string)
def main():
    bst = BinarySearchTree()
    while True:
        print("1. Masukkan node")
        print("2. Hapus node")
        print("3. Traversal pre order")
        print("4. Mulai chat")
        print("5. Exit")
        pilih = int(input("Masukkan pilihan: "))
        if pilih == 1:
            nilai = int(input("Masukkan nilai (integer): "))
            teks = input("Masukkan teks: ")
            bst.insert(nilai, teks)
            print(f"Node ({nilai}) dengan teks '{teks}' berhasil dimasukkan.")
        elif pilih == 2:
            nilai = int(input("Masukkan nilai node yang ingin dihapus: "))
            if bst.remove(nilai):
                print(f"Proses hapus node {nilai} selesai.")
        elif pilih == 3:
            bst.tranversalpreOrder()
        elif pilih == 4:
            bst.Chat()
        elif pilih == 5:
            print("Program selesai. Terima kasih!")
            break
        else:
            print("Pilihan tidak valid, silakan masukkan angka 1-5.")
        print()
if __name__ == '__main__':
    main()