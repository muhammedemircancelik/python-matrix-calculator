def is_matrices_addable_or_subtractable_equal(dimensions1: tuple[int, int], dimensions2: tuple[int, int]) -> bool:
    return dimensions1[0] == dimensions2[0] and dimensions1[1] == dimensions2[1]

def is_matrices_multipliable(dimensions1: tuple[int, int], dimensions2: tuple[int, int]) -> bool:
    return dimensions1[1] == dimensions2[0]

def get_matrix(dimensions: tuple[int, int]) -> list[float]:
    """get a row major matrix from console inputs"""
    matrix: list[float] = [0.0] * (dimensions[0] * dimensions[1])
    for i in range(dimensions[0]):
        while True:
            row_input: list[str] = input(f"Enter {i + 1}{"st" if i + 1 == 1 else ("nd" if i + 1 == 2 else ("rd" if i + 1 == 3 else "th"))} row: ").split()
            if len(row_input) != dimensions[1]:
                print("Invalid input: Number of row entries does not match the selected column count.")
                continue

            try:
                for j in range(dimensions[1]):
                    matrix[i * dimensions[1] + j] = float(row_input[j])
                break
            except ValueError:
                print("Invalid input: Per element must be number")
                continue
    return matrix

def get_matrix_dimensions(prompt: str = "Enter matrix dimensions (row_size x column_size): ") -> tuple[int, int]:
    """get matrix dimensions from console inputs"""
    matrix_row_size: int = 0
    matrix_column_size: int = 0
    while True:
        matrix_size_str: str = input(prompt)
        matrix_size_separeted_str_list: list[str] = matrix_size_str.lower().split("x")
        if len(matrix_size_separeted_str_list) != 2:
            print("Invalid input: Invalid format")
            continue

        try:
            matrix_row_size = int(matrix_size_separeted_str_list[0])
            matrix_column_size = int(matrix_size_separeted_str_list[1])
        except ValueError:
            print("Invalid Input: Per element must be a positive integer")
            continue

        if matrix_row_size < 1 or matrix_column_size < 1:
            print("Invalid Input: Per element must be a positive integer")
            continue

        break

    return (matrix_row_size, matrix_column_size)

def add_two_matrix(matrix1: list[float], dimensions1: tuple[int, int], matrix2: list[float], dimensions2: tuple[int, int]) -> tuple[list[float] | None, tuple[int, int] | None]:
    if not is_matrices_addable_or_subtractable_equal(dimensions1, dimensions2):
        return (None, None)

    final_matrix: list[float] = [0.0] * (dimensions1[0] * dimensions1[1])
    for i in range(dimensions1[0]):
        for j in range(dimensions1[1]):
            current_idx: int = i * dimensions1[1] + j
            final_matrix[current_idx] = matrix1[current_idx] + matrix2[current_idx]

    return (final_matrix, dimensions1)

def subtract_two_matrix(matrix1: list[float], dimensions1: tuple[int, int], matrix2: list[float], dimensions2: tuple[int, int]) -> tuple[list[float] | None, tuple[int, int] | None]:
    if not is_matrices_addable_or_subtractable_equal(dimensions1, dimensions2):
        return (None, None)

    final_matrix: list[float] = [0.0] * (dimensions1[0] * dimensions1[1])
    for i in range(dimensions2[0] * dimensions2[1]):
        final_matrix[i] = -matrix2[i]
    return add_two_matrix(matrix1, dimensions1, final_matrix, dimensions2)

def multiply_two_matrix(matrix1: list[float], dimensions1: tuple[int, int], matrix2: list[float], dimensions2: tuple[int, int]) -> tuple[list[float] | None, tuple[int, int] | None]:
    if not is_matrices_multipliable(dimensions1, dimensions2):
        return (None, None)

    final_matrix_dimensions: tuple[int, int] = (dimensions1[0], dimensions2[1])
    final_matrix: list[float] = [0.0] * (final_matrix_dimensions[0] * final_matrix_dimensions[1])
    for i in range(dimensions1[0]):
        for j in range(dimensions2[1]):
            value: float = 0.0
            for k in range(dimensions2[0]):
                value += matrix1[i * dimensions1[1] + k] * matrix2[k * dimensions2[1] + j]
            final_matrix[i * final_matrix_dimensions[1] + j] = value
    return (final_matrix, final_matrix_dimensions)

def matrix_to_string(matrix: list[float], dimensions: tuple[int, int]):
    max_matrix_element_char_size: int = 0
    str_matrix: list[str] = [""] * (dimensions[0] * dimensions[1])
    for i in range(dimensions[0] * dimensions[1]):
        str_element: str = str(matrix[i])
        max_matrix_element_char_size = max(max_matrix_element_char_size, len(str_element) + 1)
        str_matrix[i] = str_element

    retrun_value: str = ""
    for i in range(dimensions[0]):
        for j in range(dimensions[1]):
            str_element: str = str_matrix[i * dimensions[1] + j]
            str_element += " " * (max_matrix_element_char_size - len(str_element))
            if j == dimensions[1] - 1 and i != dimensions[0] - 1:
                str_element += "\n"
            retrun_value += str_element

    return retrun_value

def main() -> None:
    print(f"{"-" * 30} Matrix Calculator {"-" * 30}")

    first_matrix_dimensions: tuple[int, int] = get_matrix_dimensions("Enter first matrix dimensions (row_size x column_size): ")
    first_matrix: list[float] = get_matrix(first_matrix_dimensions)

    second_matrix_dimensions: tuple[int, int] = get_matrix_dimensions("Enter second matrix dimensions (row_size x column_size): ")
    second_matrix: list[float] = get_matrix(second_matrix_dimensions)

    is_addable_or_subtractable: bool = is_matrices_addable_or_subtractable_equal(first_matrix_dimensions, second_matrix_dimensions)
    is_multipliable: bool = is_matrices_multipliable(first_matrix_dimensions, second_matrix_dimensions)
    if not is_addable_or_subtractable and not is_multipliable:
        print("This dimensions of the selected matrices are not compatible with any matrix operation")
        return

    final_matrix: list[float] | None
    final_matrix_dimensions: tuple[int, int] | None
    while True:
        operator: str = input(f"Select operator ({"+, -, *" if is_addable_or_subtractable and is_multipliable else ("+, -" if is_addable_or_subtractable else "*")}): ").strip()
        if is_addable_or_subtractable and operator == "+":
            final_matrix, final_matrix_dimensions = add_two_matrix(first_matrix, first_matrix_dimensions, second_matrix, second_matrix_dimensions)
        elif is_addable_or_subtractable and operator == "-":
            final_matrix, final_matrix_dimensions = subtract_two_matrix(first_matrix, first_matrix_dimensions, second_matrix, second_matrix_dimensions)
        elif is_multipliable and operator == "*":
            final_matrix, final_matrix_dimensions = multiply_two_matrix(first_matrix, first_matrix_dimensions, second_matrix, second_matrix_dimensions)
        else:
            print("Invalid input: Invalid operator.")
            continue

        if final_matrix is None or final_matrix_dimensions is None:
            print("Error: Calculation result not a matrix")
            continue

        print(f"Result:\n{matrix_to_string(final_matrix, final_matrix_dimensions)}")

        if not is_addable_or_subtractable:
            break

        is_requre_exit: bool = False
        while True:
            response: str = input("Would you like to perform another calculation for the same matrices? (y/Y: yes, n/N: no): ").lower()
            if response == "y":
                break

            if response == "n":
                is_requre_exit = True
                break

        if is_requre_exit:
            break

    print("Bye!")

if __name__ == "__main__":
    main()