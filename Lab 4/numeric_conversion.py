
# decode a single hexadecimal digit and return value.
def hex_char_decode(digit):
    hex_digits = "0123456789abcdef"
    return hex_digits.index(digit.lower())

# decode a hexadecimal string and return value.
def hex_string_decode(hex_string):
    decimal_value = 0
    hex_string = hex_string.lower().replace("0x", "")
    for i, digit in enumerate(reversed(hex_string)):
        decimal_value += hex_char_decode(digit) * (16 ** i)
    return decimal_value

# decode a binary string and return value.
def binary_string_decode(binary_string):
    decimal_value = 0
    binary_string = binary_string.lower().replace("0b", "")
    for i, bit in enumerate(reversed(binary_string)):
        decimal_value += int(bit) * (2 ** i)
    return decimal_value

# decode a binary string, re-encodes it as hexadecimal, and return hexadecimal string.
def binary_to_hex(binary_string):
    hex_digits = "0123456789abcdef"
    binary_string = binary_string.lower().replace("0b", "")
    decimal_value = binary_string_decode(binary_string)
    hex_string = ""
    while decimal_value > 0:
        remainder = decimal_value % 16
        hex_string = hex_digits[remainder] + hex_string
        decimal_value //= 16
    return hex_string


def main():
    # display main menu and prompts the user for option. Return the option selected.
    def main_menu():
        print("")
        print("Decoding Menu")
        print("-------------")
        print("1. Decode hexadecimal")
        print("2. Decode binary")
        print("3. Convert binary to hexadecimal")
        print("4. Quit")
        return input("Please enter an option: ")


    # while loop for options and print results.
    while True:
        option = main_menu()
        if option == "1":
            hex_string = input("Please enter the numeric string to convert: ")
            decimal_value = hex_string_decode(hex_string)
            print("Result:", decimal_value)
        elif option == "2":
            binary_string = input("Please enter the numeric string to convert: ")
            decimal_value = binary_string_decode(binary_string)
            print("Result:", decimal_value)
        elif option == "3":
            binary_string = input("Please enter the binary string to convert: ")
            hex_string = binary_to_hex(binary_string)
            print("Result:", hex_string)
        elif option == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == '__main__':
    main()