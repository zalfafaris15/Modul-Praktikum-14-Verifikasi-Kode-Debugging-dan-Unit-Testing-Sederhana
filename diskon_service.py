# diskon_service.py
class DiskonCalculator:
    def hitung_diskon(self, harga_awal: float, persentase_diskon: int) -> float:
        jumlah_diskon = harga_awal * persentase_diskon / 100
        harga_akhir = harga_awal - jumlah_diskon
        
        # HAPUS BARIS BUG PPN DI BAWAH INI:
        # harga_akhir = harga_akhir + (harga_akhir * 0.1) 
        
        return harga_akhir