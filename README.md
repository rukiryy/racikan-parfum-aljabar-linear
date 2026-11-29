# Racikan Parfum

Project web ini memakai cerita racikan parfum untuk mempelajari Sistem Persamaan Linear (SPL), Operasi Baris Elementer (OBE), rank, dan nullitas. Pengguna menentukan tiga bahan—Bergamot/Citrus, Sandalwood/Woody, dan Amber/Resin—serta target kekuatan aroma Top, Heart, dan Base Note. Setiap angka pada matriks menunjukkan kekuatan relatif suatu bahan terhadap sebuah note. Program membentuk persamaan `Ax = b`, lalu mereduksi matriks diperbanyak `[A | b]` untuk mencari takaran bahan.

Aplikasi dibuat dengan Python dan Streamlit, sehingga tampil di browser tanpa JavaScript yang perlu ditulis. Hasilnya menunjukkan apakah target punya solusi tunggal, banyak solusi, atau tidak punya solusi; juga menampilkan rank, nullitas, bentuk eselon baris tereduksi, dan setiap langkah OBE.

## Menjalankan aplikasi

1. Pastikan Python sudah terpasang.
2. Buka terminal di folder project ini.
3. Install dependency satu kali:

   ```powershell
   python -m pip install -r requirements.txt
   ```

4. Jalankan:

   ```powershell
   python -m streamlit run streamlit_app.py
   ```

5. Buka alamat yang ditampilkan di terminal, biasanya `http://localhost:8501`.

Tekan `Ctrl+C` di terminal untuk menghentikan aplikasi.

## Contoh racikan

- **Citrus Woody Fresh** — contoh dengan satu solusi.
- **Warm Amber Night** — contoh racikan berbeda dengan satu solusi.
- **Banyak kemungkinan** — contoh dengan variabel bebas.
- **Target tidak cocok** — contoh sistem yang tidak konsisten.
- **Atur sendiri** — pengguna dapat mengubah matriks komposisi dan target note.

## Cara membaca input

Matriks `A` memiliki tiga baris (`Top`, `Heart`, `Base`) dan tiga kolom bahan (`Bergamot`, `Sandalwood`, `Amber`). Vektor `b` berisi target aroma dalam urutan yang sama. Vektor solusi `x` berisi takaran bahan.

Nilai matriks dan target diisi langsung melalui tabel angka pada halaman. Di hasil, aplikasi menampilkan juga persamaan SPL dalam bentuk aljabar sebelum matriks diperbanyak. Jika solusi tunggal mengandung takaran negatif, aplikasi memberi peringatan bahwa hasil tersebut tidak dapat dibuat secara fisik.

## Konsep yang diterapkan

- Penyusunan SPL `Ax = b` dan matriks diperbanyak `[A | b]`.
- Tiga OBE: menukar baris, mengalikan baris dengan konstanta bukan nol, dan menambahkan kelipatan suatu baris ke baris lain.
- Reduksi Gauss–Jordan hingga bentuk eselon baris tereduksi.
- Konsistensi: sistem memiliki solusi jika `rank(A) = rank([A | b])`.
- Rank dan nullitas: `rank(A) + nullitas(A) = jumlah bahan`.
- Solusi tunggal, solusi dengan parameter bebas, atau sistem tanpa solusi.

## Struktur file

- `streamlit_app.py` — tampilan web, contoh racikan, reduksi OBE, dan penentuan solusi.
- `requirements.txt` — dependency Streamlit.

Angka racikan pada aplikasi adalah contoh untuk belajar aljabar, bukan formula parfum siap pakai atau petunjuk keamanan bahan kosmetik.
