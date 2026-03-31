def input_temperature(temp_str: str) -> int:
    temp: int = int(temp_str)
    return temp


def test_temperature() -> None:
    print("=== Garden Temperature ===\n")
    try:
        temp_test1: str = "25"
        print(f"Input data is ’{temp_test1}’")
        temp: int = input_temperature(temp_test1)
        print(f"Temperature is now {temp}°C\n")

    except Exception as e:
        print(f"Caught input_temperature error: {e}\n")

    try:
        temp_test2: str = "abc"
        print(f"Input data is ’{temp_test2}’")
        temp2: int = input_temperature(temp_test2)
        print(f"Tempearture is now {temp2}°C\n")

    except Exception as e:
        print(f"Caught input_temperature error: {e}\n")


if __name__ == "__main__":
    test_temperature()
    print("All tests completed - program didn't crash!")
