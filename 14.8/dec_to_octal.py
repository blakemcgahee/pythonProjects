def dec_to_octal(decimal):
    octal = ''
    while decimal != 0:
        remainder = decimal % 8
        octal = str(remainder) + octal
        decimal //= 8
    return octal


if __name__ == '__main__':
    dec = int(input())
    print(dec_to_octal(dec))