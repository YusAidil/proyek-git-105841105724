VERSION = "1.0.0"
SIMBOL_OPERASI = {"1": "+", "2": "-", "3": "*", "4": "/"}


def baca_angka(prompt):
    try:
        return float(input(prompt).strip())
    except ValueError as exc:
        raise ValueError("Masukkan angka yang valid.") from exc


def hitung(pilihan, angka_pertama, angka_kedua):
    if pilihan == "1":
        return angka_pertama + angka_kedua
    if pilihan == "2":
        return angka_pertama - angka_kedua
    if pilihan == "3":
        return angka_pertama * angka_kedua
    if pilihan == "4":
        if angka_kedua == 0:
            raise ValueError("Pembagian dengan nol tidak diizinkan.")
        return angka_pertama / angka_kedua
    raise ValueError("Operasi belum didukung.")


def main():
    riwayat = []

    while True:
        print(f"\nKalkulator Interaktif v{VERSION}")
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

        if pilihan == "5":
            if not riwayat:
                print("Belum ada riwayat perhitungan.")
            else:
                print("Riwayat perhitungan:")
                for perhitungan in riwayat:
                    print(perhitungan)
            continue

        if pilihan in {"1", "2", "3", "4"}:
            try:
                angka_pertama = baca_angka("Masukkan angka pertama: ")
                angka_kedua = baca_angka("Masukkan angka kedua: ")
                hasil = hitung(pilihan, angka_pertama, angka_kedua)
            except ValueError as exc:
                print(f"Input tidak valid: {exc}")
                continue
            riwayat.append(
                f"{angka_pertama:g} {SIMBOL_OPERASI[pilihan]} "
                f"{angka_kedua:g} = {hasil:g}"
            )
            print(f"Hasil: {hasil:g}")


if __name__ == "__main__":
    main()
