def hitung(pilihan, angka_pertama, angka_kedua):
    if pilihan == "1":
        return angka_pertama + angka_kedua
    if pilihan == "2":
        return angka_pertama - angka_kedua
    if pilihan == "3":
        return angka_pertama * angka_kedua
    if pilihan == "4":
        return angka_pertama / angka_kedua
    raise ValueError("Operasi belum didukung.")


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

        if pilihan in {"1", "2", "3", "4"}:
            angka_pertama = float(input("Masukkan angka pertama: "))
            angka_kedua = float(input("Masukkan angka kedua: "))
            hasil = hitung(pilihan, angka_pertama, angka_kedua)
            print(f"Hasil: {hasil:g}")
        else:
            print("Fitur ini akan tersedia setelah implementasi operasinya.")


if __name__ == "__main__":
    main()
