from .tiket import Tiket

class Pelanggan:
    def __init__(self,nama: str, saldo: float):
        self.nama = nama
        self.saldo = saldo
        self.daftar_tiket: list[Tiket] =[]

    def pesan_tiket(self, tiket: Tiket) -> None:
        total = tiket.hitung_total()
        if total > self.saldo:
            print(f"Saldo {self.nama} tidak cukup untuk memesan tiket {tiket.judul_film}.")   
            return
        self.saldo -= total 
        self.daftar_tiket.append(tiket)
        print(f"✅{self.nama} berhasil membeli tiket {tiket.judul_film} seharga Rp {total:,.0f}")

    def tampilkan_info(self) -> None: 
        print(f"\n 👤 Pelanggan: {self.nama}")
        print(f"💰 Saldo: Rp {self.saldo:,.0f}")
        if not self.daftar_tiket:
            print("📭 Belum ada tiket yang dibeli.")
        else:
            print("🎟️ Tiket yang dibeli:")
            for tiket in self.daftar_tiket:
                print(f" - {tiket}") 
      