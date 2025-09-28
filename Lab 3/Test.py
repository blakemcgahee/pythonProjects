import math

# variables for storing values
total_sum = 0.0
num_calculation = 0
current_result = 0.0


def menu():
    print("Current Result: ", current_result)
    print("Calculator Menu")
    print("---------------")
    print("0. Exit Program")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exponentiation")
    print("6. Logarithm")
    print("7. Display Average")
    return int(input("Enter Menu Selection: "))


# return input and assign result variable.
def get_result(prompt):
    operand_str = input(prompt)
    if operand_str.upper() == "RESULT":
        return current_result
    else:
        return float(operand_str)


# loop for choice and perform math for results
while True:
    selection = menu()
    if selection == 1:
        operand1 = get_result("Enter first operand: ")
        operand2 = get_result("Enter second operand: ")
        current_result = float(operand1 + operand2)
    elif selection == 2:
        operand1 = get_result("Enter first operand: ")
        operand2 = get_result("Enter second operand: ")
        results_sub = float(operand1 - operand2)
    elif selection == 3:
        operand1 = get_result("Enter first operand: ")
        operand2 = get_result("Enter second operand: ")
        results_mul = float(operand1 * operand2)
    elif selection == 4:
        operand1 = get_result("Enter first operand: ")
        operand2 = get_result("Enter second operand: ")
        if operand2 != 0:
            results_div = float(operand1 / operand2)
            current_result = results_div
        #        print("Current Result: ", current_result)
        else:
            print("Error: Division by zero")
    elif selection == 5:
        operand1 = get_result("Enter first operand: ")
        operand2 = get_result("Enter second operand: ")
        results_exp = math.pow(operand1, operand2)
    elif selection == 6:
        operand1 = get_result("Enter first operand: ")
        operand2 = get_result("Enter second operand: ")
        current_result = math.log(operand2, operand1, )
    elif selection == 7:
        if num_calculation == 0:
            print("Error: No calculations yet to average!")
            avg_break = int(input("Enter Menu Selection: "))
            if avg_break == 0:
                print("Thanks for using this calculator. Goodbye!")
                break
        else:
            print("Sum of calculations:", "{:.2f}".format(total_sum))
            print("Number of calculations:", num_calculation)
            average = total_sum / num_calculation
            print("Average of calculations: ", "{:.2f}".format(average))
            catchall_break = int(input("Enter Menu Selection: "))
            if catchall_break == 0:
                print("Thanks for using this calculator. Goodbye!")
                break
    elif selection == 0:
        print("Thanks for using this calculator. Goodbye!")
        break
    else:
        print("Error: Invalid selection!")
        catchall_break = int(input("Enter Menu Selection: "))
        if catchall_break == 0:
            print("Thanks for using this calculator. Goodbye!")
            break
    # average for total and calculations
    total_sum += current_result
    num_calculation += 1
