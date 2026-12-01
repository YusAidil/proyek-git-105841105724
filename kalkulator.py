def main():
    while True:
        print("\nKalkulator Interaktif")
        print("1. Tambah")
        print("2. Kurang")
        print("3. Kali")
        print("4. Bagi")
        print("5. Riwayat")
        print("0. Keluar")

        pilihan = input("Pilih operasi: ").strip()
        if pilihan == "0":
            print("Sampai jumpa!")
            break
        if pilihan not in {"1", "2", "3", "4", "5"}:
            print("Pilihan tidak valid.")
            continue

        print("Fitur ini akan tersedia setelah implementasi operasinya.")


if __name__ == "__main__":
    main()
