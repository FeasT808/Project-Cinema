from domain.pelanggan import Pelanggan
from domain.tiket_reguler import TiketReguler
from domain.tiket_VIP import TiketVIP

def menu():
    print("\n=== MENU PEMESANAN ===")
    print("1. Pesan Tiket Reguler")
    print("2. Pesan Tiket VIP")
    print("3. Lihat Daftar Tiket")
    print("4. Keluar")

def main():
    print("🎬=== SISTEM PEMESANAN TIKET BIOSKOP ===🎬")
    nama = input("Masukkan nama pelanggan: ")
    saldo = float(input("Masukan Saldo awal: Rp"))
    pelanggan = Pelanggan(nama, saldo)

    while True:
        menu()
        pilihan = input("Pilih menu (1-4): ")

        if pilihan == '1':
            judul = input("Masukkan judul film: ")
            harga = float(input("Harga dasar: Rp "))
            kursi = input("Masukkan nomor kursi: ")
            tiket = TiketReguler(judul, harga, kursi )
            pelanggan.pesan_tiket(tiket)

        elif pilihan == '2':
            judul = input("Masukkan judul film: ")
            harga = float(input("Harga dasar: Rp "))
            kursi = input("Masukkan nomor kursi: ")
            bonus_snack = input("Bonus snack: ")
            tiket = TiketVIP(judul, harga, kursi, bonus_snack)
            pelanggan.pesan_tiket(tiket)

        elif pilihan == '3':
            pelanggan.tampilkan_info()
        
        elif pilihan == '4':
            print("\n Terima kasih! Berikut ringkasan belanja:")
            pelanggan.tampilkan_info()
            break
        else:
            print("❌ Pilihan tidak valid. Silakan coba lagi.")
                  
if __name__ == "__main__":
    main()
