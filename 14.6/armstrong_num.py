a, b = input().split()
a,b = int(a), int(b)

for i in range(a, b + 1):

    num_digits = 0
    temp = i
    while temp > 0:
        last_digit = temp % 10
        num_digits += 1
        temp //= 10

    total = 0
    temp = i
    while temp > 0:
        last_digit = temp % 10
        total += last_digit ** num_digits
        temp //= 10

    if total == i:
        print(total)
