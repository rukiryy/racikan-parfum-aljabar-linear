import streamlit as st

TOLERANCE = 0.000001


def format_number(number):
    """Tampilkan angka dengan ringkas."""
    if abs(number - round(number)) < TOLERANCE:
        return str(int(round(number)))
    return str(round(number, 2))


def format_matrix(matrix, is_augmented=False):
    """Ubah matriks menjadi teks agar mudah dibaca."""
    text = ""

    for row in matrix:
        text += "[ "

        for column in range(len(row)):
            if is_augmented and column == len(row) - 1:
                text += "| "

            text += format_number(row[column])

            if column < len(row) - 1:
                text += "   "

        text += " ]\n"

    return text


def gauss_jordan(matrix, is_augmented=False):
    """Reduksi matriks dengan OBE dan simpan setiap langkahnya."""
    # Salin matriks supaya data awal tetap bisa ditampilkan.
    reduced_matrix = []
    for row in matrix:
        reduced_matrix.append(row.copy())

    row_count = len(reduced_matrix)
    column_count = len(reduced_matrix[0])
    pivot_columns = []
    steps = ["Matriks awal:\n" + format_matrix(reduced_matrix, is_augmented)]
    pivot_row = 0

    # Cari satu pivot untuk setiap kolom.
    for column in range(column_count):
        if pivot_row == row_count:
            break

        # Cari angka bukan nol yang bisa dijadikan pivot.
        selected_row = pivot_row
        while selected_row < row_count:
            if abs(reduced_matrix[selected_row][column]) >= TOLERANCE:
                break
            selected_row += 1

        # Kalau satu kolom isinya nol, lanjut ke kolom berikutnya.
        if selected_row == row_count:
            continue

        # OBE pertama: tukar baris jika pivot ada di baris lain.
        if selected_row != pivot_row:
            temporary_row = reduced_matrix[pivot_row]
            reduced_matrix[pivot_row] = reduced_matrix[selected_row]
            reduced_matrix[selected_row] = temporary_row

            steps.append(
                f"Tukar R{pivot_row + 1} dengan R{selected_row + 1}:\n"
                + format_matrix(reduced_matrix, is_augmented)
            )

        # OBE kedua: buat pivot bernilai 1 dengan membagi satu baris.
        pivot = reduced_matrix[pivot_row][column]
        if abs(pivot - 1) >= TOLERANCE:
            for position in range(column_count):
                reduced_matrix[pivot_row][position] = (
                    reduced_matrix[pivot_row][position] / pivot
                )

            steps.append(
                f"Bagi R{pivot_row + 1} dengan {format_number(pivot)}:\n"
                + format_matrix(reduced_matrix, is_augmented)
            )

        # OBE ketiga: buat angka lain di kolom pivot menjadi nol.
        for row in range(row_count):
            if row == pivot_row:
                continue

            factor = reduced_matrix[row][column]
            if abs(factor) < TOLERANCE:
                continue

            for position in range(column_count):
                reduced_matrix[row][position] = (
                    reduced_matrix[row][position]
                    - factor * reduced_matrix[pivot_row][position]
                )

                if abs(reduced_matrix[row][position]) < TOLERANCE:
                    reduced_matrix[row][position] = 0

            steps.append(
                f"R{row + 1} dikurangi {format_number(factor)} kali "
                f"R{pivot_row + 1}:\n" + format_matrix(reduced_matrix, is_augmented)
            )

        pivot_columns.append(column)
        pivot_row += 1

    return reduced_matrix, pivot_columns, steps


def main():
    st.set_page_config(page_title="Racikan Parfum", page_icon="🧴")
    st.title("Racikan Parfum Sederhana")
    st.write(
        "Cari takaran dua bahan parfum untuk mencapai dua target aroma "
        "menggunakan SPL dan OBE."
    )
    st.info(
        "Angka berikut adalah contoh untuk belajar matematika, "
        "bukan formula parfum sungguhan."
    )

    # Setiap preset berisi matriks bahan dan target aromanya.
    choice = st.selectbox(
        "Pilih contoh:",
        [
            "Racikan dengan satu jawaban",
            "Banyak racikan",
            "Target tidak cocok",
        ],
    )

    if choice == "Racikan dengan satu jawaban":
        matrix = [[1, 1], [1, 2]]
        target = [7, 11]
        equations = ["x1 + x2 = 7  (Top Note)", "x1 + 2x2 = 11  (Heart Note)"]
    elif choice == "Banyak racikan":
        matrix = [[1, 1], [2, 2]]
        target = [7, 14]
        equations = ["x1 + x2 = 7  (Top Note)", "2x1 + 2x2 = 14  (Heart Note)"]
    else:
        matrix = [[1, 1], [2, 2]]
        target = [7, 15]
        equations = ["x1 + x2 = 7  (Top Note)", "2x1 + 2x2 = 15  (Heart Note)"]

    st.write("x1 = takaran bahan Citrus")
    st.write("x2 = takaran bahan Floral")
    st.write("Persamaan SPL:")

    for equation in equations:
        st.code(equation)

    # Tambahkan target di kolom terakhir untuk membentuk matriks [A|b].
    augmented_matrix = []
    for row_number in range(len(matrix)):
        new_row = matrix[row_number].copy()
        new_row.append(target[row_number])
        augmented_matrix.append(new_row)

    st.write("Matriks diperbanyak [A|b]:")
    st.code(format_matrix(augmented_matrix, True))

    if st.button("Hitung dengan OBE"):
        # Reduksi A dan [A|b] untuk mencari rank dan status solusi.
        reduced_a, pivot_columns_a, unused_steps = gauss_jordan(matrix)
        reduced_augmented, pivot_columns_augmented, steps = gauss_jordan(
            augmented_matrix, True
        )

        rank_a = len(pivot_columns_a)
        rank_augmented = len(pivot_columns_augmented)
        nullity = 2 - rank_a
        consistent = rank_a == rank_augmented

        st.subheader("Hasil")
        st.write(f"rank(A) = {rank_a}")
        st.write(f"nullitas(A) = 2 - {rank_a} = {nullity}")
        st.write(f"rank([A|b]) = {rank_augmented}")

        if not consistent:
            st.error("Tidak ada solusi: rank(A) berbeda dari rank([A|b]).")
        elif rank_a == 2:
            # Jika setiap variabel punya pivot, ambil solusi dari kolom target.
            solution = [0, 0]

            for row in range(rank_a):
                pivot_column = pivot_columns_a[row]
                solution[pivot_column] = reduced_augmented[row][2]

            st.success("Solusi tunggal ditemukan.")
            st.write(f"Takaran Citrus (x1) = {format_number(solution[0])}")
            st.write(f"Takaran Floral (x2) = {format_number(solution[1])}")
        else:
            st.info("Ada banyak solusi karena terdapat variabel bebas.")
            st.write("Dari EBT, x1 + x2 = 7.")
            st.write("Misalkan x2 = t, maka x1 = 7 - t.")

        st.write("Bentuk eselon baris tereduksi:")
        st.code(format_matrix(reduced_augmented, True))

        with st.expander("Lihat langkah OBE"):
            for step_number in range(len(steps)):
                st.write(f"Langkah {step_number + 1}")
                st.code(steps[step_number])


if __name__ == "__main__":
    main()
