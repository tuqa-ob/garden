def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        print(5 / 0)
    elif operation_number == 2:
        open("non_existent_file.txt")
    elif operation_number == 3:
        print("abc" + 3)
    else:
        return


def test_error_types() -> None:
    print("=== Garden Error Types Demo ===")
    for i in range(5):
        print(f"Testing operation {i}...")

        try:
            garden_operations(i)
            print("Operation completed successfully")

        except ValueError as e:
            print("Caught ValueError:", e)

        except ZeroDivisionError as e:
            print("Caught ZeroDivisionError:", e)

        except FileNotFoundError as e:
            print("Caught FileNotFoundError:", e)

        except TypeError as e:
            print("Caught TypeError:", e)

    print("\nAll error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
