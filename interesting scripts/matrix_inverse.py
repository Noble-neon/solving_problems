from fractions import Fraction


def format_augmented_matrix(aug: list[list[Fraction]], n: int) -> str:
    """Format [A | I] with a vertical bar separating the left and right halves."""
    left_str = [[str(x) for x in row[:n]] for row in aug]
    right_str = [[str(x) for x in row[n:]] for row in aug]

    col_widths = [
        max(len(left_str[r][c]) for r in range(n)) for c in range(n)
    ] + [
        max(len(right_str[r][c]) for r in range(n)) for c in range(n)
    ]

    lines = []
    for r in range(n):
        left_part = " ".join(
            left_str[r][c].rjust(col_widths[c]) for c in range(n)
        )
        right_part = " ".join(
            right_str[r][c].rjust(col_widths[n + c]) for c in range(n)
        )
        lines.append(f"[ {left_part} | {right_part} ]")
    return "\n".join(lines)


def gauss_jordan_inverse(matrix: list[list[int | float | Fraction]]) -> list[list[Fraction]] | None:
    """Compute A^{-1} via Gauss-Jordan elimination and print each step."""
    n = len(matrix)
    if n == 0 or any(len(row) != n for row in matrix):
        raise ValueError("Input must be a non-empty n x n square matrix.")

    # Build augmented matrix [A | I] using exact Fractions
    aug: list[list[Fraction]] = [
        [Fraction(matrix[i][j]) for j in range(n)]
        + [Fraction(1 if i == j else 0) for j in range(n)]
        for i in range(n)
    ]

    step_num = 1
    print(f"Step {step_num}: Initial augmented matrix [A | I]")
    print(format_augmented_matrix(aug, n))
    print()

    for col in range(n):
        # 1. Find a non-zero pivot in column `col` at or below row `col`
        pivot_row = None
        for row in range(col, n):
            if aug[row][col] != 0:
                pivot_row = row
                break

        if pivot_row is None:
            print("Matrix is singular (zero column below diagonal); inverse does not exist.")
            return None

        # 2. Swap rows if needed
        if pivot_row != col:
            aug[col], aug[pivot_row] = aug[pivot_row], aug[col]
            step_num += 1
            print(f"Step {step_num}: Swap R{col + 1} <-> R{pivot_row + 1}")
            print(format_augmented_matrix(aug, n))
            print()

        # 3. Normalize pivot row so pivot becomes 1
        pivot_val = aug[col][col]
        if pivot_val != 1:
            aug[col] = [val / pivot_val for val in aug[col]]
            step_num += 1
            print(f"Step {step_num}: R{col + 1} <- (1 / {pivot_val}) * R{col + 1}")
            print(format_augmented_matrix(aug, n))
            print()

        # 4. Eliminate all other entries in column `col` (above and below)
        for row in range(n):
            if row != col and aug[row][col] != 0:
                factor = aug[row][col]
                aug[row] = [
                    aug[row][k] - factor * aug[col][k] for k in range(2 * n)
                ]
                step_num += 1
                print(f"Step {step_num}: R{row + 1} <- R{row + 1} - ({factor}) * R{col + 1}")
                print(format_augmented_matrix(aug, n))
                print()

    inverse = [row[n:] for row in aug]
    print("Final Inverse A^{-1}:")
    for row in inverse:
        print("  [" + ", ".join(str(x) for x in row) + "]")
    return inverse


if __name__ == "__main__":
    A = [
        [1, 2, 1],
        [2, 5, 3],
        [1, 0, 2],
    ]
    gauss_jordan_inverse(A)