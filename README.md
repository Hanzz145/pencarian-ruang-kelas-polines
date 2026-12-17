# UNITY Room Finder

Aplikasi web Streamlit untuk mencari ruang kelas berdasarkan gedung, nomor
ruang, lantai, kapasitas, tanggal, dan waktu penggunaan. Hasil pencarian
menampilkan kapasitas, fasilitas, jadwal pada hari yang dipilih, serta status
ruangan.

## Menjalankan aplikasi

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

Buka alamat lokal yang ditampilkan Streamlit (biasanya
`http://localhost:8501`).

## Login demonstrasi

- Username: bebas, tidak boleh kosong
- Peran: Mahasiswa atau Admin PBM
- Password: `1234`

Peran yang dipilih ditampilkan pada sidebar. Pilihan peran dan password
bersama ini hanya untuk demonstrasi, bukan autentikasi atau kontrol akses
produksi. Ganti mekanisme login, kontrol izin, dan sumber data sebelum
digunakan untuk layanan produksi.
