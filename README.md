# Racikan Parfum Sederhana

Aplikasi pembelajaran Sistem Persamaan Linear (SPL) dengan model simulasi tiga bahan parfum: Citrus, Floral, dan Woody. Ketiganya dipasangkan dengan tiga target aroma: Top Note, Heart Note, dan Base Note. Aplikasi memperlihatkan proses Operasi Baris Elementer (OBE), rank, nullitas, serta jenis solusi.

> Nama dan angka pada model hanya untuk latihan matematika. Koefisiennya dipilih sebagai contoh, bukan hasil pengujian atau data kimia, dan bukan formula parfum sungguhan maupun panduan keselamatan bahan kosmetik.

## Cerita dan model

- `x1` adalah takaran simulasi Citrus, `x2` Floral, dan `x3` Woody.
- Baris matriks `A` mewakili target aroma; kolomnya mewakili bahan.
- `b` berisi nilai target untuk Top Note, Heart Note, dan Base Note.

Preset **Racikan tiga bahan (3x3)** menggunakan koefisien contoh berikut:

```text
x1 + x2 + x3 = 6          (Top Note)
x1 + 2x2 + x3 = 9         (Heart Note)
2x1 + x2 + 3x3 = 10       (Base Note)
```

Salah satu jawabannya adalah `x1 = 2`, `x2 = 3`, dan `x3 = 1`. Contohnya dihitung dengan memasukkan nilai itu ke persamaan: Top Note `2 + 3 + 1 = 6`, Heart Note `2 + 2(3) + 1 = 9`, dan Base Note `2(2) + 3 + 3(1) = 10`. Koefisien hanya bobot dalam model SPL, bukan klaim tentang bagaimana bahan parfum nyata menghasilkan aroma.

Bobot dan target `6`, `9`, `10` dipilih sebagai angka latihan agar perhitungan mudah diperiksa. Misalnya, koefisien `2` untuk Floral pada Heart Note hanya berarti `x2` dihitung dua kali pada persamaan tersebut; itu bukan hasil eksperimen atau klaim bahwa Floral sungguhan menghasilkan aroma dua kali lebih kuat. Model ini menunjukkan cara kerja SPL, bukan cara meracik atau memprediksi parfum nyata.

Contoh dasar 2x2 tetap tersedia: Citrus (`x1`) dan Floral (`x2`) untuk target Top Note dan Heart Note.

## Menggunakan aplikasi

1. Jalankan aplikasi mengikuti petunjuk di bagian berikutnya.
2. Preset **Racikan tiga bahan (3x3)** dibuka lebih dulu. Kamu juga bisa memilih contoh 2x2 atau **Input sendiri**.
3. Untuk input sendiri, pilih ukuran 2x2 atau 3x3, lalu masukkan koefisien dan nilai target. `x1` hingga `xN` mewakili bahan; setiap persamaan mewakili satu target aroma.
4. Pilih **Hitung dengan OBE** untuk melihat rank, nullitas, jenis solusi, bentuk eselon baris tereduksi, dan langkah hitung.

Contoh yang tersedia:

1. **Racikan tiga bahan (3x3)** - sistem dengan Citrus, Floral, dan Woody di atas, hasil `x1 = 2`, `x2 = 3`, `x3 = 1`.
2. **Racikan dasar dengan satu jawaban (2x2)** - `x1 + x2 = 7` dan `x1 + 2x2 = 11`, hasil `x1 = 3`, `x2 = 4`.
3. **Banyak racikan (2x2)** - `x1 + x2 = 7` dan `2x1 + 2x2 = 14`, memiliki variabel bebas.
4. **Target tidak cocok (2x2)** - `x1 + x2 = 7` dan `2x1 + 2x2 = 15`, sehingga tidak ada solusi.

## Konsep aljabar linear

- Matriks diperbanyak `[A|b]` berisi koefisien dan target.
- Gauss-Jordan melakukan pertukaran baris, membuat pivot bernilai 1, dan menghilangkan elemen lain di kolom pivot.
- `rank(A)` adalah jumlah pivot pada matriks koefisien.
- Sistem konsisten jika `rank(A) = rank([A|b])`.
- `nullitas(A) = jumlah variabel - rank(A)`.
- Hasil SPL dapat berupa solusi tunggal, banyak solusi, atau tidak ada solusi.

## Menjalankan secara lokal

Pastikan Python tersedia. Jalankan perintah berikut dari folder project:

```powershell
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py
```

Buka alamat yang ditampilkan terminal, biasanya `http://localhost:8501`. Biarkan terminal tetap berjalan saat aplikasi digunakan. Tekan `Ctrl+C` untuk menghentikannya.

Tes solver dapat dijalankan dengan:

```powershell
python -B -m unittest -v test_solver
```

## Menjalankan secara online

1. Push file project ke repository GitHub.
2. Buka `https://share.streamlit.io` dan masuk dengan GitHub.
3. Pilih repository dan branch project, lalu tetapkan `streamlit_app.py` sebagai main file.
4. Deploy dan gunakan URL `.streamlit.app` yang diberikan.

## Arsitektur dan peta kode

Alur program: pilih contoh atau input sendiri -> bentuk `A`, `b`, dan `[A|b]` -> reduksi Gauss-Jordan -> hitung rank/nullitas -> tampilkan solusi dan langkah OBE.

- `format_number()` dan `format_matrix()` merapikan tampilan angka dan matriks.
- `format_equation()` membentuk tampilan persamaan dari koefisien.
- `gauss_jordan()` melakukan OBE dan mencatat langkahnya.
- `format_solution()` menampilkan solusi variabel, termasuk variabel bebas.
- `main()` menangani contoh, input 2x2/3x3, rank, nullitas, dan hasil di Streamlit.

## Dokumen project

- [streamlit_app.py](streamlit_app.py) - antarmuka, cerita model parfum, dan perhitungan SPL/OBE.
- [test_solver.py](test_solver.py) - tes contoh 2x2 serta solusi tunggal, banyak solusi, dan inkonsistensi 3x3.
- [requirements.txt](requirements.txt) - dependency Streamlit.
- [140810250026_Farrel Athariz Saffa_Dokumentasi_Projek Alin.pdf](140810250026_Farrel%20Athariz%20Saffa_Dokumentasi_Projek%20Alin.pdf) - latar belakang/model, arsitektur, peta kode, cuplikan kode, dan petunjuk menjalankan.
- [140810250026_Farrel Athariz Saffa_Slide_Projek Alin.pptx](140810250026_Farrel%20Athariz%20Saffa_Slide_Projek%20Alin.pptx) - presentasi yang sudah dirapikan agar teks tidak bertumpuk dan cuplikan kode terbaca.
