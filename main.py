import csv
from collections import deque

BOOK_FILE = "perpus.csv"

# Hash Map
books = {}

# Queue
borrow_queue = deque()


# =========================
# LOAD DATA
# =========================
def load_books():
    books.clear()

    try:
        with open(BOOK_FILE, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                books[row["id"]] = row

    except FileNotFoundError:
        with open(BOOK_FILE, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["id", "title", "author", "stock"])


# =========================
# SAVE DATA
# =========================
def save_books():
    with open(BOOK_FILE, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(["id", "title", "author", "stock"])

        for book in books.values():
            writer.writerow([
                book["id"],
                book["title"],
                book["author"],
                book["stock"]
            ])


# =========================
# CREATE
# =========================
def tambah_buku():
    print("\n=== TAMBAH BUKU ===")

    id_buku = input("ID Buku : ")

    if id_buku in books:
        print("ID sudah digunakan!")
        return

    judul = input("Judul Buku : ")
    penulis = input("Penulis : ")
    stok = input("Stok : ")

    books[id_buku] = {
        "id": id_buku,
        "title": judul,
        "author": penulis,
        "stock": stok
    }

    save_books()
    print("Buku berhasil ditambahkan.")


# =========================
# READ
# =========================
def tampil_buku():
    print("\n=== DATA BUKU ===")

    if not books:
        print("Data kosong.")
        return

    print("-" * 60)

    for book in books.values():
        print(
            f"ID: {book['id']} | "
            f"Judul: {book['title']} | "
            f"Penulis: {book['author']} | "
            f"Stok: {book['stock']}"
        )


# =========================
# UPDATE
# =========================
def update_buku():
    print("\n=== UPDATE BUKU ===")

    id_buku = input("Masukkan ID Buku : ")

    if id_buku not in books:
        print("Buku tidak ditemukan!")
        return

    judul = input("Judul Baru : ")
    penulis = input("Penulis Baru : ")
    stok = input("Stok Baru : ")

    books[id_buku] = {
        "id": id_buku,
        "title": judul,
        "author": penulis,
        "stock": stok
    }

    save_books()
    print("Data berhasil diupdate.")


# =========================
# DELETE
# =========================
def hapus_buku():
    print("\n=== HAPUS BUKU ===")

    id_buku = input("Masukkan ID Buku : ")

    if id_buku in books:
        del books[id_buku]
        save_books()
        print("Data berhasil dihapus.")
    else:
        print("Buku tidak ditemukan.")


# =========================
# SEARCHING
# =========================
def cari_buku():
    print("\n=== CARI BUKU ===")

    id_buku = input("Masukkan ID Buku : ")

    if id_buku in books:
        book = books[id_buku]

        print("\nData ditemukan")
        print(f"ID      : {book['id']}")
        print(f"Judul   : {book['title']}")
        print(f"Penulis : {book['author']}")
        print(f"Stok    : {book['stock']}")
    else:
        print("Buku tidak ditemukan.")


# =========================
# SORTING
# =========================
def sort_buku():
    print("\n=== SORTING JUDUL BUKU ===")

    hasil = sorted(
        books.values(),
        key=lambda x: x["title"].lower()
    )

    for book in hasil:
        print(
            f"{book['id']} | "
            f"{book['title']} | "
            f"{book['author']} | "
            f"Stok: {book['stock']}"
        )


# =========================
# QUEUE PEMINJAMAN
# =========================
def antre_pinjam():
    print("\n=== ANTRE PINJAM ===")

    nama = input("Nama Peminjam : ")
    id_buku = input("ID Buku : ")

    if id_buku not in books:
        print("Buku tidak ditemukan!")
        return

    borrow_queue.append((nama, id_buku))

    print("Berhasil masuk antrean.")


def proses_pinjam():
    print("\n=== PROSES PINJAM ===")

    if not borrow_queue:
        print("Antrean kosong.")
        return

    nama, id_buku = borrow_queue.popleft()

    stok = int(books[id_buku]["stock"])

    if stok > 0:
        books[id_buku]["stock"] = str(stok - 1)
        save_books()

        print(f"{nama} berhasil meminjam buku {id_buku}")
    else:
        print("Stok habis.")


# =========================
# MENU
# =========================
def menu():
    load_books()

    while True:
        print("\n")
        print("=" * 40)
        print(" SISTEM MANAJEMEN PERPUSTAKAAN ")
        print("=" * 40)
        print("1. Tambah Buku")
        print("2. Tampilkan Buku")
        print("3. Update Buku")
        print("4. Hapus Buku")
        print("5. Cari Buku")
        print("6. Urutkan Buku")
        print("7. Antre Peminjaman")
        print("8. Proses Peminjaman")
        print("0. Keluar")

        pilih = input("Pilih Menu : ")

        if pilih == "1":
            tambah_buku()

        elif pilih == "2":
            tampil_buku()

        elif pilih == "3":
            update_buku()

        elif pilih == "4":
            hapus_buku()

        elif pilih == "5":
            cari_buku()

        elif pilih == "6":
            sort_buku()

        elif pilih == "7":
            antre_pinjam()

        elif pilih == "8":
            proses_pinjam()

        elif pilih == "0":
            print("Program selesai.")
            break

        else:
            print("Pilihan tidak valid.")


menu()