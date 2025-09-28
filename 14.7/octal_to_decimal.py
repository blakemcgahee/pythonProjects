def octal_string_decode(oct):
    if oct[0] == '0':
        oct = oct[1:]

    bit_index = len(oct) - 1
    decimal_number = 0
    for digit in oct:
       decimal_number += int(digit) * 8 ** bit_index
       bit_index  -= 1
    return decimal_number

if __name__ == '__main__':
    octal_string = input()
    print(octal_string_decode(octal_string))