red_part = int(input())
green_part = int(input())
blue_part = int(input())

min_value = red_part


if green_part < min_value:
        min_value = green_part

if blue_part < min_value:
    min_value = blue_part

print(red_part - min_value,
      green_part - min_value,
      blue_part - min_value)