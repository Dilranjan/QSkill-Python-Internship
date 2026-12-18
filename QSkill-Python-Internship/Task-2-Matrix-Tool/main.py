
# QSkill Python Internship - Task 2
# Matrix Operations Tool using NumPy

import numpy as np


def input_matrix(name):
    print(f"\nEnter elements of {name}:")
    rows = int(input("Number of rows: "))
    cols = int(input("Number of columns: "))

    matrix = []

    for i in range(rows):
        row = list(map(float, input(
            f"Enter row {i + 1} (space separated): "
        ).split()))

        if len(row) != cols:
            print("Invalid number of elements!")
            return None

        matrix.append(row)

    return np.array(matrix)


def display_matrix(matrix):
    print("\nResult:")
    print(np.array2string(matrix, precision=2))


def main():
    while True:
        print("\n" + "=" * 45)
        print("       MATRIX OPERATIONS TOOL")
        print("=" * 45)

        print("1. Matrix Addition")
        print("2. Matrix Subtraction")
        print("3. Matrix Multiplication")
        print("4. Matrix Transpose")
        print("5. Matrix Determinant")
        print("6. Exit")

        choice = input("\nSelect an operation (1-6): ")

        if choice == "6":
            print("\nThank you for using Matrix Tool!")
            break

        if choice not in ["1", "2", "3", "4", "5"]:
            print("Invalid choice! Try again.")
            continue

        matrix_a = input_matrix("Matrix A")

        if matrix_a is None:
            continue

        try:
            if choice in ["1", "2", "3"]:
                matrix_b = input_matrix("Matrix B")

                if matrix_b is None:
                    continue

                if choice == "1":
                    result = matrix_a + matrix_b
                    display_matrix(result)

                elif choice == "2":
                    result = matrix_a - matrix_b
                    display_matrix(result)

                elif choice == "3":
                    result = matrix_a @ matrix_b
                    display_matrix(result)

            elif choice == "4":
                result = matrix_a.T
                display_matrix(result)

            elif choice == "5":
                if matrix_a.shape[0] != matrix_a.shape[1]:
                    print("Determinant requires a square matrix!")
                    continue

                result = np.linalg.det(matrix_a)
                print("\nDeterminant:", round(result, 2))

        except ValueError as error:
            print("\nOperation error:", error)

        except Exception as error:
            print("\nUnexpected error:", error)


if __name__ == "__main__":
    main()
