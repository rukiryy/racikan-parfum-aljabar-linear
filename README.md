# Racikan Parfum Sederhana

Aplikasi web kecil untuk belajar Sistem Persamaan Linear (SPL), Operasi Baris Elementer (OBE), rank, dan nullitas. Contohnya memakai dua bahan parfum, Citrus dan Floral, untuk mencapai dua target aroma: Top Note dan Heart Note.

Modelnya ditulis `Ax = b`:

- `A` berisi kontribusi dua bahan terhadap dua target aroma.
- `x1` adalah takaran Citrus dan `x2` adalah takaran Floral.
- `b` adalah target Top Note dan Heart Note.

Angka yang digunakan adalah contoh matematika, bukan formula parfum sungguhan.

## Menjalankan aplikasi

1. Pastikan Python sudah terpasang.
2. Buka terminal di folder project ini.
3. Install dependency satu kali:

   ```powershell
   python -m pip install -r requirements.txt
   ```

4. Jalankan aplikasi:

   ```powershell
   python -m streamlit run streamlit_app.py
   ```

5. Buka alamat yang ditampilkan terminal, biasanya `http://localhost:8501`.

Tekan `Ctrl+C` di terminal untuk menghentikan aplikasi.

## Tiga contoh di aplikasi

1. **Racikan dengan satu jawaban** - `x1 + x2 = 7` dan `x1 + 2x2 = 11`, sehingga Citrus = 3 dan Floral = 4.
2. **Banyak racikan** - `x1 + x2 = 7` dan `2x1 + 2x2 = 14`, sehingga ada variabel bebas dan banyak pasangan takaran.
3. **Target tidak cocok** - `x1 + x2 = 7` dan `2x1 + 2x2 = 15`, sehingga sistem tidak memiliki solusi.

## Konsep aljabar linear

- Matriks diperbanyak `[A|b]` mewakili SPL.
- Gauss-Jordan melakukan tiga OBE: menukar baris, membagi baris agar pivot menjadi 1, dan menghilangkan angka lain pada kolom pivot.
- Banyak pivot pada `A` menentukan `rank(A)`.
- Sistem konsisten jika `rank(A) = rank([A|b])`.
- `nullitas(A) = jumlah variabel - rank(A)`.
- Hasilnya dapat berupa solusi tunggal, banyak solusi, atau tidak ada solusi.

## Arsitektur dan peta kode

Tampilan dan perhitungan ada di [streamlit_app.py](streamlit_app.py). Streamlit menampilkan halaman di browser, sedangkan fungsi Python melakukan reduksi dan menampilkan hasil.

- Baris 6-10: `format_number()` merapikan tampilan angka.
- Baris 13-32: `format_matrix()` menampilkan matriks.
- Baris 34-113: `gauss_jordan()` melakukan OBE dan mencatat langkahnya.
- Baris 116-209: `main()` menampilkan pilihan contoh, membentuk `[A|b]`, menghitung rank/nullitas, dan menampilkan solusi.
- Baris 212-213: menjalankan `main()` saat aplikasi dimulai.

Alur program: pilih contoh -> bentuk matriks -> lakukan OBE -> bandingkan rank -> tampilkan jenis solusi dan langkah hitung.

## Menjalankan secara online

Aplikasi dapat diterbitkan melalui Streamlit Community Cloud:

1. Push file project ke repository GitHub.
2. Buka `https://share.streamlit.io` dan masuk dengan GitHub.
3. Buat aplikasi baru, lalu pilih repository, branch, dan `streamlit_app.py`.
4. Pilih Deploy. Setelah selesai, gunakan URL `.streamlit.app` yang diberikan.

## File project

- `streamlit_app.py` - tampilan aplikasi dan logika SPL/OBE.
- `requirements.txt` - dependency Streamlit.
- `Dokumentasi_Racikan_Parfum_Final.pdf` - latar belakang, arsitektur, cuplikan kode, peta kode, dan cara menjalankan.
- `Slide_Presentasi_Racikan_Parfum_Final_Dengan_Kode.pptx` - slide visual dengan cuplikan kode Python, arsitektur, peta kode, dan cara menjalankan.
