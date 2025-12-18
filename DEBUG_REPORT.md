# Laporan Penelusuran Bug (Debugging Report)

**Kasus:** Bug PPN 10% pada perhitungan harga akhir.

## 1. Gejala Kesalahan (Symptom)
Saat menjalankan `test_diskon_advanced.py`, muncul pesan error:
`AssertionError: 736.2629999999999 != 669.33 within 2 places`

## 2. Langkah Debugging (Menggunakan pdb)
Penelusuran dilakukan dengan menyisipkan `pdb.set_trace()` di dalam fungsi `hitung_diskon`.

**Hasil Log di Terminal:**
- **Perintah `p harga_setelah_diskon`**: Hasilnya `669.33`.
- **Perintah `p harga_akhir`**: Hasilnya `736.26...`.

## 3. Analisis Penyebab
Ditemukan baris kode `harga_akhir = harga_setelah_diskon + (harga_setelah_diskon * 0.1)`. Baris ini secara tidak sengaja menambahkan PPN 10%, padahal fungsi seharusnya hanya menghitung diskon.

## 4. Tindakan Perbaikan
Menghapus baris simulasi bug PPN tersebut agar fungsi kembali menghasilkan nilai murni setelah diskon.