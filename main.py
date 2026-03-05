def tambah (a, b):
    return a + b

def kurang (a, b):
    return a - b

def kali (a, b):
    return a * b

def bagi (a, b):
    if b == 0:
        return "Error: Pembagian dengan 0 tidak bisa"
    return a / b

# Tampilan Menu
def tampilan_menu():
    print("=== Kalkulator Sederhana ===")
    print("1. Tambah (+)")
    print("2. Kurang (-)")
    print("3. Kali (*)")
    print("4. Bagi (/)")
    print("Ketik 'quit' untuk keluar")

# Fungsi Utama
def main():
    while True:
        tampilan_menu()

        # Input User
        pilihan = input("Pilih operasi (1/2/3/4) atau 'quit' untuk keluar: ")

        if pilihan.lower() == "quit":
            print("Terima kasih!")
            break

        if pilihan not in ["1", "2", "3", "4"]:
            print("Pilihan tidak valid. Silakan coba lagi.")
            continue

        angka1 = float(input("Masukkan angka pertama: "))
        angka2 = float(input("Masukkan angka kedua: "))

        # Proses Operasi
        if pilihan == "1":
            hasil = tambah(angka1, angka2)
        elif pilihan == "2":
            hasil = kurang(angka1, angka2)
        elif pilihan == "3":
            hasil = kali(angka1, angka2)
        elif pilihan == "4":
            hasil = bagi(angka1, angka2)

        print(f"Hasil: {hasil}")

        lagi = input("Apakah ingin melakukan perhitungan lain? (y/n): ")
        if lagi.lower() != "y":
            print("Terima kasih!")
            break

main()
