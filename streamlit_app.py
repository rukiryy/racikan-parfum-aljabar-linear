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


def format_equation(coefficients, target):
    """Ubah satu baris matriks menjadi persamaan."""
    terms = []

    # Abaikan koefisien nol agar persamaan lebih ringkas.
    for column in range(len(coefficients)):
        coefficient = coefficients[column]
        if abs(coefficient) < TOLERANCE:
            continue

        variable = f"x{column + 1}"
        magnitude = abs(coefficient)
        coefficient_text = ""
        if abs(magnitude - 1) >= TOLERANCE:
            coefficient_text = format_number(magnitude)

        term = coefficient_text + variable
        if len(terms) == 0:
            if coefficient < 0:
                terms.append("-" + term)
            else:
                terms.append(term)
        elif coefficient < 0:
            terms.append(" - " + term)
        else:
            terms.append(" + " + term)

    if len(terms) == 0:
        left_side = "0"
    else:
        left_side = "".join(terms)

    return left_side + " = " + format_number(target)


def gauss_jordan(matrix, is_augmented=False):
    """Reduksi matriks dengan OBE dan simpan setiap langkahnya."""
    # Salin matriks supaya proses reduksi tidak mengubah input awal.
    reduced_matrix = []
    for row in matrix:
        reduced_matrix.append(row.copy())

    row_count = len(reduced_matrix)
    column_count = len(reduced_matrix[0])
    pivot_columns = []
    steps = ["Matriks awal:\n" + format_matrix(reduced_matrix, is_augmented)]
    pivot_row = 0

    for column in range(column_count):
        if pivot_row == row_count:
            break

        # Cari pivot di baris tersisa; kolom tanpa pivot dilewati.
        selected_row = pivot_row
        while selected_row < row_count:
            if abs(reduced_matrix[selected_row][column]) >= TOLERANCE:
                break
            selected_row += 1

        if selected_row == row_count:
            continue

        if selected_row != pivot_row:
            temporary_row = reduced_matrix[pivot_row]
            reduced_matrix[pivot_row] = reduced_matrix[selected_row]
            reduced_matrix[selected_row] = temporary_row

            steps.append(
                f"Tukar R{pivot_row + 1} dengan R{selected_row + 1}:\n"
                + format_matrix(reduced_matrix, is_augmented)
            )

        # Buat pivot bernilai 1 sebelum menghilangkan angka lain di kolomnya.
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

        # OBE Ri <- Ri - kRp membuat elemen selain pivot menjadi nol.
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


def format_solution(reduced_matrix, pivot_columns, variable_count, ingredient_names=None):
    """Tampilkan nilai variabel atau bentuk solusi dengan parameter."""
    # Variabel tanpa pivot adalah variabel bebas, ditulis sebagai t1, t2, ...
    free_columns = []
    for column in range(variable_count):
        if column not in pivot_columns:
            free_columns.append(column)

    solutions = []
    for column in range(variable_count):
        variable_name = f"x{column + 1}"
        if ingredient_names is not None:
            variable_name = f"{ingredient_names[column]} ({variable_name})"

        if column in free_columns:
            parameter = free_columns.index(column) + 1
            solutions.append(f"{variable_name} = t{parameter}")
            continue

        pivot_row = pivot_columns.index(column)
        row = reduced_matrix[pivot_row]
        terms = []

        if abs(row[-1]) >= TOLERANCE:
            terms.append(format_number(row[-1]))

        for free_index in range(len(free_columns)):
            free_column = free_columns[free_index]
            coefficient = -row[free_column]
            if abs(coefficient) < TOLERANCE:
                continue

            parameter = f"t{free_index + 1}"
            magnitude = abs(coefficient)
            coefficient_text = ""
            if abs(magnitude - 1) >= TOLERANCE:
                coefficient_text = format_number(magnitude)
            term = coefficient_text + parameter

            if len(terms) == 0:
                if coefficient < 0:
                    terms.append("- " + term)
                else:
                    terms.append(term)
            elif coefficient < 0:
                terms.append(" - " + term)
            else:
                terms.append(" + " + term)

        if len(terms) == 0:
            expression = "0"
        else:
            expression = "".join(terms)
        solutions.append(f"{variable_name} = {expression}")

    return solutions


def main():
    st.set_page_config(page_title="Racikan Parfum", page_icon="🧴")
    st.title("Racikan Parfum Sederhana")
    st.write(
        "Susun sistem persamaan linear 2x2 atau 3x3, lalu selesaikan "
        "menggunakan Operasi Baris Elementer (OBE)."
    )
    st.info(
        "Angka berikut adalah contoh untuk belajar matematika, "
        "bukan formula parfum sungguhan."
    )

    # Cerita Citrus/Floral dan Top/Heart Note hanya menjelaskan contoh 2x2.
    st.subheader("Bahan parfum dalam model")
    fragrance_columns = st.columns(3)

    with fragrance_columns[0]:
        st.markdown("**Citrus | x1**")
        st.write("Bahan simulasi pertama.")

    with fragrance_columns[1]:
        st.markdown("**Floral | x2**")
        st.write("Bahan simulasi kedua.")

    with fragrance_columns[2]:
        st.markdown("**Woody | x3**")
        st.write("Bahan simulasi ketiga untuk model 3x3.")

    st.subheader("Target aroma")
    target_columns = st.columns(3)

    with target_columns[0]:
        st.markdown("**Top Note**")
        st.write("Target aroma pertama.")

    with target_columns[1]:
        st.markdown("**Heart Note**")
        st.write("Target aroma kedua.")

    with target_columns[2]:
        st.markdown("**Base Note**")
        st.write("Target aroma ketiga untuk model 3x3.")

    st.caption(
        "Contoh 2x2 memakai Citrus, Floral, Top Note, dan Heart Note. "
        "Model 3x3 menambahkan Woody dan Base Note. Semua angka hanya simulasi."
    )
    st.subheader("Bagaimana angka dan campuran dihitung?")
    st.write(
        "Citrus, Floral, dan Woody adalah label bahan untuk latihan. x1, x2, "
        "dan x3 menyatakan takaran simulasi; setiap baris menghitung satu "
        "target aroma."
    )
    st.write(
        "Angka 1, 2, dan 3 adalah bobot contoh yang dipilih untuk latihan "
        "SPL. Contohnya, angka 2 pada Floral di baris Heart Note berarti "
        "x2 dihitung dua kali di persamaan itu, bukan klaim bahwa Floral "
        "nyata menghasilkan aroma dua kali lebih kuat."
    )
    st.code(
        "Target      Citrus (x1)  Floral (x2)  Woody (x3)  b\n"
        "Top Note          1            1            1       6\n"
        "Heart Note        1            2            1       9\n"
        "Base Note         2            1            3      10"
    )
    st.write(
        "Maka persamaannya adalah Top Note: x1 + x2 + x3 = 6; "
        "Heart Note: x1 + 2x2 + x3 = 9; Base Note: 2x1 + x2 + 3x3 = 10."
    )
    st.write(
        "Jika x1 = 2, x2 = 3, dan x3 = 1, hasilnya Top Note = 2 + 3 + 1 = 6, "
        "Heart Note = 2 + 2(3) + 1 = 9, dan Base Note = 2(2) + 3 + 3(1) = 10. "
        "Jadi angka target didapat dengan menjumlahkan bobot kali takaran."
    )
    st.warning(
        "Semua bobot dan target ini dipilih sebagai contoh matematika, bukan "
        "berasal dari eksperimen, resep, atau data kimia parfum. Model SPL "
        "ini tidak memprediksi aroma dan bukan formula untuk membuat parfum."
    )

    choice = st.selectbox(
        "Pilih contoh atau input sendiri:",
        [
            "Racikan tiga bahan (3x3)",
            "Racikan dasar dengan satu jawaban (2x2)",
            "Banyak racikan (2x2)",
            "Target tidak cocok (2x2)",
            "Input sendiri",
        ],
    )

    if choice == "Input sendiri":
        size = st.selectbox("Ukuran sistem:", ["2 x 2", "3 x 3"])
        variable_count = 2
        if size == "3 x 3":
            variable_count = 3

        # Input manual memakai nama target umum sesuai jumlah persamaan.
        target_labels = []
        for row in range(variable_count):
            target_labels.append(f"Target aroma {row + 1}")

        st.caption(
            "Untuk input sendiri, x1 hingga xN adalah bahan yang kamu tentukan "
            "dan setiap baris adalah satu target aroma."
        )
        st.caption(
            "Masukkan koefisien setiap variabel dan nilai di ruas kanan. "
            "Angka desimal juga bisa digunakan."
        )
        matrix = []
        target = []

        for row in range(variable_count):
            st.write(f"Persamaan {row + 1}")
            input_columns = st.columns(variable_count + 1)
            coefficients = []

            for column in range(variable_count):
                with input_columns[column]:
                    value = st.number_input(
                        f"x{column + 1}",
                        value=0.0,
                        step=1.0,
                        format="%g",
                        key=f"coefficient-{variable_count}-{row}-{column}",
                    )
                coefficients.append(value)

            with input_columns[variable_count]:
                right_side = st.number_input(
                    "Target",
                    value=0.0,
                    step=1.0,
                    format="%g",
                    key=f"target-{variable_count}-{row}",
                )

            matrix.append(coefficients)
            target.append(right_side)
    else:
        # Preset memakai bahan dan target aroma dari cerita contoh parfum.
        if choice == "Racikan dasar dengan satu jawaban (2x2)":
            matrix = [[1, 1], [1, 2]]
            target = [7, 11]
            target_labels = ["Top Note", "Heart Note"]
        elif choice == "Banyak racikan (2x2)":
            matrix = [[1, 1], [2, 2]]
            target = [7, 14]
            target_labels = ["Top Note", "Heart Note"]
        elif choice == "Target tidak cocok (2x2)":
            matrix = [[1, 1], [2, 2]]
            target = [7, 15]
            target_labels = ["Top Note", "Heart Note"]
        else:
            matrix = [[1, 1, 1], [1, 2, 1], [2, 1, 3]]
            target = [6, 9, 10]
            target_labels = ["Top Note", "Heart Note", "Base Note"]
        variable_count = len(matrix[0])

    if choice == "Racikan tiga bahan (3x3)":
        st.write("Variabel: x1 = Citrus, x2 = Floral, x3 = Woody")
    elif choice == "Input sendiri":
        st.write("Variabel: x1 hingga xN sesuai bahan yang kamu tentukan")
    else:
        st.write("Variabel: x1 = Citrus, x2 = Floral")
    st.write("Persamaan SPL:")
    for row in range(len(matrix)):
        st.markdown(f"**{target_labels[row]}**")
        st.code(format_equation(matrix[row], target[row]))

    augmented_matrix = []
    for row in range(len(matrix)):
        augmented_row = matrix[row].copy()
        augmented_row.append(target[row])
        augmented_matrix.append(augmented_row)

    st.write("Matriks diperbanyak [A|b]:")
    st.code(format_matrix(augmented_matrix, True))

    if st.button("Hitung dengan OBE"):
        unused_reduced_a, pivot_columns_a, unused_steps = gauss_jordan(matrix)
        reduced_augmented, pivot_columns_augmented, steps = gauss_jordan(
            augmented_matrix, True
        )

        # Rank menentukan konsistensi; selisih jumlah variabel dan rank adalah nullitas.
        rank_a = len(pivot_columns_a)
        rank_augmented = len(pivot_columns_augmented)
        nullity = variable_count - rank_a
        consistent = rank_a == rank_augmented

        st.subheader("Hasil")
        st.write(f"rank(A) = {rank_a}")
        st.write(f"nullitas(A) = {variable_count} - {rank_a} = {nullity}")
        st.write(f"rank([A|b]) = {rank_augmented}")

        ingredient_names = []
        if choice == "Racikan tiga bahan (3x3)":
            ingredient_names = ["Citrus", "Floral", "Woody"]
        elif choice != "Input sendiri":
            ingredient_names = ["Citrus", "Floral"]
        else:
            for variable in range(variable_count):
                ingredient_names.append(f"Bahan {variable + 1}")

        if not consistent:
            st.error("Tidak ada solusi: rank(A) berbeda dari rank([A|b]).")
        elif rank_a == variable_count:
            st.success("Hasil akhir racikan simulasi: target aroma tercapai.")
            for solution in format_solution(
                reduced_augmented,
                pivot_columns_augmented,
                variable_count,
                ingredient_names,
            ):
                st.write(solution)
            st.caption("Nilai ini satuan model untuk belajar, bukan takaran ml atau formula parfum nyata.")
        else:
            st.info("Ada banyak solusi karena terdapat variabel bebas.")
            for solution in format_solution(
                reduced_augmented,
                pivot_columns_augmented,
                variable_count,
                ingredient_names,
            ):
                st.write(solution)

        st.write("Bentuk eselon baris tereduksi:")
        st.code(format_matrix(reduced_augmented, True))

        with st.expander("Lihat langkah OBE"):
            for step_number in range(len(steps)):
                st.write(f"Langkah {step_number + 1}")
                st.code(steps[step_number])


if __name__ == "__main__":
    main()
