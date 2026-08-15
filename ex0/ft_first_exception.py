def input_temperature(temp_str: str) -> int:
    number = int(temp_str)
    return number


def test_temperature() -> None:
    print("=== Garden Temperature ===")
    print()

    valid_input = "25"
    print(f"Input data is '{valid_input}'")

    try:
        temperature = input_temperature(valid_input)
        print(f"Temperature is now {temperature}°C")
    except ValueError as error:
        print(f"Caught input_temperature error: {error}")

    print()

    invalid_input = "abc"
    print(f"Input data is '{invalid_input}'")

    try:
        temperature = input_temperature(invalid_input)
        print(f"Temperature is now {temperature}°C")
    except ValueError as error:
        print(f"Caught input_temperature error: {error}")

    print()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
