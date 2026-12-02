def convert_hexadecimal_to_binary(hexadecimal_str: str) -> str:
    if len(hexadecimal_str) == 0:
        raise ValueError("Hexadecimal string cannot be empty")

    hexadecimal_digits = "0123456789ABCDEF"
    binary_str = ""

    for char in hexadecimal_str.upper():
        if char not in hexadecimal_digits:
            raise ValueError("Invalid hexadecimal character")

        decimal_val = hexadecimal_digits.index(char)

        binary_digit = ""

        if decimal_val == 0:
            binary_digit = "0000"

        while decimal_val > 0:
            remainder = decimal_val % 2
            binary_digit = str(remainder) + binary_digit
            decimal_val = decimal_val // 2

        binary_str = binary_str + binary_digit.zfill(4)

    return binary_str.lstrip("0") or "0"


if __name__ == "__main__":
    try:
        hexadecimal_str = input("Enter a hexadecimal number: ")
        binary_val = convert_hexadecimal_to_binary(hexadecimal_str)
        print(binary_val)

    except ValueError as e:
        print(type(e).__name__)
        print(str(e))
