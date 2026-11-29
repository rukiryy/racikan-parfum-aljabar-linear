import math

import streamlit as st


EPSILON = 1e-9
INGREDIENTS = ["Bergamot / Citrus", "Sandalwood / Woody", "Amber / Resin"]
NOTES = ["Top Note", "Heart Note", "Base Note"]

FORMULAS = {
    "Citrus Woody Fresh": {
        "matrix": [[3, 1, 1], [1, 2, 1], [1, 1, 3]],
        "target": [10, 8, 10],
    },
    "Warm Amber Night": {
        "matrix": [[1, 0, 1], [0, 2, 1], [1, 1, 2]],
        "target": [4, 7, 9],
    },
    "Banyak kemungkinan": {
        "matrix": [[1, 1, 0], [2, 2, 0], [0, 0, 1]],
        "target": [3, 6, 2],
    },
    "Target tidak cocok": {
        "matrix": [[1, 1, 0], [2, 2, 0], [0, 0, 1]],
        "target": [3, 7, 2],
    },
}
CUSTOM_FORMULA = "Atur sendiri"


def format_number(value: float) -> str:
    if abs(value) < EPSILON:
        value = 0.0
    return f"{value:.4f}".rstrip("0").rstrip(".")


def format_matrix(matrix: list[list[float]]) -> str:
    return "\n".join(
        "| " + "  ".join(format_number(value) for value in row) + " |"
        for row in matrix
    )


def clean_row(row: list[float]) -> list[float]:
    return [0.0 if abs(value) < EPSILON else value for value in row]


def reduce_rows(
    matrix: list[list[float]],
) -> tuple[list[list[float]], list[int], list[str]]:
    """Reduksi matriks ke EBT dan catat setiap OBE."""
    result = [row[:] for row in matrix]
    row_count = len(result)
    column_count = len(result[0])
    pivot_columns: list[int] = []
    steps = ["Matriks awal:\n" + format_matrix(result)]
    pivot_row = 0

    for column in range(column_count):
        if pivot_row == row_count:
            break
        best_row = max(range(pivot_row, row_count), key=lambda row: abs(result[row][column]))
        if abs(result[best_row][column]) < EPSILON:
            continue

        if best_row != pivot_row:
            result[pivot_row], result[best_row] = result[best_row], result[pivot_row]
            steps.append(
                f"Tukar baris R{pivot_row + 1} ↔ R{best_row + 1}:\n"
                f"{format_matrix(result)}"
            )

        pivot = result[pivot_row][column]
        if abs(pivot - 1) >= EPSILON:
            result[pivot_row] = clean_row(
                [value / pivot for value in result[pivot_row]]
            )
            steps.append(
                f"Skalakan R{pivot_row + 1} ← R{pivot_row + 1}/"
                f"({format_number(pivot)}):\n{format_matrix(result)}"
            )

        for row in range(row_count):
            if row == pivot_row or abs(result[row][column]) < EPSILON:
                continue
            factor = result[row][column]
            result[row] = clean_row(
                [
                    value - factor * pivot_value
                    for value, pivot_value in zip(result[row], result[pivot_row])
                ]
            )
            steps.append(
                f"Eliminasi R{row + 1} ← R{row + 1} − "
                f"({format_number(factor)})R{pivot_row + 1}:\n"
                f"{format_matrix(result)}"
            )

        pivot_columns.append(column)
        pivot_row += 1

    return result, pivot_columns, steps


def solve_system(matrix: list[list[float]], target: list[float]) -> dict:
    """Selesaikan Ax=b dan tentukan konsistensi, rank, serta nullitas."""
    if len(matrix) != len(target):
        raise ValueError("Jumlah target harus sama dengan jumlah baris matriks.")
    if not matrix or any(len(row) != len(matrix[0]) for row in matrix):
        raise ValueError("Matriks harus memiliki baris dengan panjang yang sama.")

    variable_count = len(matrix[0])
    augmented = [row[:] + [target_value] for row, target_value in zip(matrix, target)]
    reduced, augmented_pivots, steps = reduce_rows(augmented)
    _, coefficient_pivots, _ = reduce_rows(matrix)
    rank = len(coefficient_pivots)
    augmented_rank = len(augmented_pivots)
    nullity = variable_count - rank
    consistent = rank == augmented_rank

    solution = None
    free_columns: list[int] = []
    if consistent:
        free_columns = [
            column
            for column in range(variable_count)
            if column not in coefficient_pivots
        ]
        if not free_columns:
            solution = [0.0] * variable_count
            for row, pivot_column in enumerate(coefficient_pivots):
                solution[pivot_column] = reduced[row][-1]

    return {
        "reduced": reduced,
        "steps": steps,
        "rank": rank,
        "augmented_rank": augmented_rank,
        "nullity": nullity,
        "consistent": consistent,
        "unique": consistent and nullity == 0,
        "solution": solution,
        "free_columns": free_columns,
        "pivot_columns": coefficient_pivots,
    }


def variable_name(index: int) -> str:
    return f"x{index + 1} ({INGREDIENTS[index]})" if index < len(INGREDIENTS) else f"x{index + 1}"


def solution_expressions(result: dict) -> list[str]:
    reduced = result["reduced"]
    pivots = result["pivot_columns"]
    free_columns = result["free_columns"]
    parameters = {column: f"t{index + 1}" for index, column in enumerate(free_columns)}
    expressions = [f"{variable_name(column)} = {parameters[column]}" for column in free_columns]

    for row, pivot_column in enumerate(pivots):
        expression = format_number(reduced[row][-1])
        for free_column in free_columns:
            coefficient = -reduced[row][free_column]
            if abs(coefficient) < EPSILON:
                continue
            sign = " + " if coefficient > 0 else " − "
            magnitude = "" if abs(coefficient - 1) < EPSILON else format_number(abs(coefficient))
            expression += f"{sign}{magnitude}{parameters[free_column]}"
        expressions.append(f"{variable_name(pivot_column)} = {expression}")
    return expressions


def format_equations(matrix: list[list[float]], target: list[float]) -> list[str]:
    equations = []
    for row_index, (row, target_value) in enumerate(zip(matrix, target)):
        terms = []
        for column_index, coefficient in enumerate(row):
            if abs(coefficient) < EPSILON:
                continue
            absolute_coefficient = abs(coefficient)
            coefficient_text = (
                ""
                if abs(absolute_coefficient - 1) < EPSILON
                else format_number(absolute_coefficient)
            )
            term = f"{coefficient_text}x_{{{column_index + 1}}}"
            if not terms:
                terms.append(f"-{term}" if coefficient < 0 else term)
            else:
                sign = "+" if coefficient > 0 else "-"
                terms.append(f"{sign} {term}")
        left_side = " ".join(terms) if terms else "0"
        equations.append(
            rf"\text{{{NOTES[row_index]}:}} \quad "
            rf"{left_side} = {format_number(target_value)}"
        )
    return equations


def load_formula() -> None:
    formula_name = st.session_state["formula_preset"]
    if formula_name == CUSTOM_FORMULA:
        return
    formula = FORMULAS[formula_name]
    for row_index, row in enumerate(formula["matrix"]):
        for column_index, value in enumerate(row):
            st.session_state[f"matrix_{row_index}_{column_index}"] = float(value)
    for row_index, value in enumerate(formula["target"]):
        st.session_state[f"target_{row_index}"] = float(value)


def render_results(matrix: list[list[float]], target: list[float]) -> None:
    result = solve_system(matrix, target)
    rank, nullity = result["rank"], result["nullity"]

    st.subheader("Hasil perhitungan")
    if not result["consistent"]:
        st.error("Racikan tidak memiliki solusi. Target profil ini tidak cocok dengan hubungan antar-bahan.")
        st.write(
            f"rank(A) = {rank}, sedangkan rank([A|b]) = {result['augmented_rank']}. "
            "Karena nilainya berbeda, sistem tidak konsisten."
        )
    elif result["unique"]:
        st.success("Solusi tunggal: ada satu racikan yang memenuhi target.")
        if any(amount < -EPSILON for amount in result["solution"]):
            st.warning(
                "Catatan: Secara matematis SPL ini punya solusi tunggal, tetapi ada "
                "takaran bernilai negatif sehingga racikan ini tidak bisa dibuat secara fisik."
            )
        columns = st.columns(3)
        for index, column in enumerate(columns):
            amount = result["solution"][index]
            column.metric(INGREDIENTS[index], f"{format_number(amount)} satuan")
    else:
        st.info("Ada tak hingga banyak racikan yang memenuhi target karena terdapat variabel bebas.")
        for expression in solution_expressions(result):
            st.write(expression)

    columns = st.columns(3)
    columns[0].metric("rank(A)", rank)
    columns[1].metric("nullitas(A)", nullity)
    columns[2].metric("rank + nullitas", f"{rank} + {nullity} = {len(matrix[0])}")
    if rank < len(matrix[0]):
        st.caption(
            "Rank lebih kecil dari jumlah bahan: ada kombinasi efek bahan yang saling bergantung."
        )

    st.write("**Model Sistem Persamaan Linear (SPL):**")
    for equation in format_equations(matrix, target):
        st.latex(equation)

    augmented = [row[:] + [target_value] for row, target_value in zip(matrix, target)]
    with st.expander("Matriks awal [A | b] dan bentuk EBT", expanded=True):
        st.write("Kolom matriks A mengikuti urutan bahan; barisnya mengikuti urutan profil aroma.")
        st.code(format_matrix(augmented))
        st.write("Bentuk eselon baris tereduksi:")
        st.code(format_matrix(result["reduced"]))

    with st.expander("Lihat langkah OBE satu per satu"):
        for index, calculation in enumerate(result["steps"], start=1):
            st.markdown(f"**Langkah {index}**")
            st.code(calculation)
        st.write(
            f"Teorema rank–nullitas: rank(A) + nullitas(A) = "
            f"{rank} + {nullity} = {len(matrix[0])} bahan."
        )


def main() -> None:
    st.set_page_config(page_title="Racikan Parfum", page_icon="🧪", layout="wide")
    st.title("Racikan Parfum")
    st.caption(
        "Cari takaran bahan untuk mencapai target Top, Heart, dan Base Note "
        "dengan SPL dan Operasi Baris Elementer."
    )

    st.info(
        "Project ini adalah simulasi matematika: angka menunjukkan kekuatan relatif "
        "setiap bahan pada tiap note, bukan resep parfum siap pakai."
    )

    preset_names = list(FORMULAS) + [CUSTOM_FORMULA]
    if "formula_preset" not in st.session_state:
        st.session_state["formula_preset"] = preset_names[0]
    default_formula = FORMULAS[preset_names[0]]
    for row_index, row in enumerate(default_formula["matrix"]):
        for column_index, value in enumerate(row):
            key = f"matrix_{row_index}_{column_index}"
            if key not in st.session_state:
                st.session_state[key] = float(value)
    for row_index, value in enumerate(default_formula["target"]):
        key = f"target_{row_index}"
        if key not in st.session_state:
            st.session_state[key] = float(value)

    st.selectbox(
        "Pilih contoh racikan",
        preset_names,
        key="formula_preset",
        on_change=load_formula,
    )
    st.write("**Bahan:** " + " · ".join(INGREDIENTS))
    st.write("**Target aroma:** " + " · ".join(NOTES))

    with st.form("formula_form"):
        st.write("**Atur komposisi bahan dan target aroma:**")
        header_columns = st.columns([1.2, 1, 1, 1, 1])
        header_columns[0].markdown("**Jenis note**")
        for column_index, ingredient in enumerate(INGREDIENTS, start=1):
            header_columns[column_index].markdown(f"**{ingredient}**")
        header_columns[4].markdown("**Target**")

        matrix_input = []
        target_input = []
        for row_index, note in enumerate(NOTES):
            columns = st.columns([1.2, 1, 1, 1, 1])
            columns[0].markdown(f"**{note}**")
            matrix_row = []
            for column_index, ingredient in enumerate(INGREDIENTS):
                matrix_row.append(
                    columns[column_index + 1].number_input(
                        f"{ingredient} untuk {note}",
                        key=f"matrix_{row_index}_{column_index}",
                        step=0.1,
                        label_visibility="collapsed",
                    )
                )
            matrix_input.append(matrix_row)
            target_input.append(
                columns[4].number_input(
                    f"Target {note}",
                    key=f"target_{row_index}",
                    step=0.1,
                    label_visibility="collapsed",
                )
            )
        submitted = st.form_submit_button("Hitung racikan dengan OBE")

    if submitted:
        try:
            render_results(matrix_input, target_input)
        except ValueError as error:
            st.error(str(error))

    st.divider()
    st.caption(
        "Dibuat oleh Farrel Athariz Saffa 140810250026"
    )


if __name__ == "__main__":
    main()
