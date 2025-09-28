import math

# set variables to something for storing values
total_sum = 0.0
num_calculation = 0
current_result = 0.0

# define function menu to display menu and return selection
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


# return seelction and assign result variable for RESULT function
def get_result(prompt):
    operand_str = input(prompt)
    if operand_str.upper() == "RESULT":
        return current_result
    else:
        return float(operand_str)


# define addition operation function to call in loop
def add():
    global current_result
    operand1 = get_result("Enter first operand: ")
    operand2 = get_result("Enter second operand: ")
    current_result = float(operand1 + operand2)
#    print("Current Result: ", current_result)


# define subtraction operation function to call in loop
def sub():
    global current_result
    operand1 = get_result("Enter first operand: ")
    operand2 = get_result("Enter second operand: ")
    results_sub = float(operand1 - operand2)
    current_result = results_sub
#error checking     print("Current Result: ", current_result)


# define multiplication operation function to call in loop
def mul():
    global current_result
    operand1 = get_result("Enter first operand: ")
    operand2 = get_result("Enter second operand: ")
    results_mul = float(operand1 * operand2)
    current_result = results_mul
#error checking     print("Current Result: ", current_result)


# define dvision operation function to call in loop
def div():
    global current_result
    operand1 = get_result("Enter first operand: ")
    operand2 = get_result("Enter second operand: ")
    if operand2 != 0:
        results_div = float(operand1 / operand2)
        current_result = results_div
# error checking        print("Current Result: ", current_result)
    else:
        print("Error: Division by zero")


# define exponent operation function to call in loop
def exp():
    global current_result
    operand1 = get_result("Enter first operand: ")
    operand2 = get_result("Enter second operand: ")
    results_exp = math.pow(operand1, operand2)
    current_result = results_exp
#error checking    print("Current Result: ", current_result)



# loop for choice and perform math for results
while True:
    selection = menu()
    if selection == 1:
        add()
    elif selection == 2:
        sub()
    elif selection == 3:
        mul()
    elif selection == 4:
        div()
    elif selection == 5:
        exp()
    # unable to get conditionaly function to work and break loop
    # instead added logic in the loop according to assignment
    elif selection == 6:
        operand1 = get_result("Enter first operand: ")
        operand2 = get_result("Enter second operand: ")
        current_result = math.log(operand2, operand1,)
    # unable to get conditionaly function to work and break loop
    # instead added logic in the loop according to assignment
    elif selection == 7:
        # error handling of invalid selection
        if num_calculation == 0:
            print("Error: No calculations yet to average!")
            avg_break = int(input("Enter Menu Selection: "))
            # built in break to not display menu and exit loop
            if avg_break == 0:
                print("Thanks for using this calculator. Goodbye!")
                break
        # calculations of sums, number of total calculations and average
        else:
            print("Sum of calculations:", "{:.2f}".format(total_sum))
            print("Number of calculations:", num_calculation)
            average = total_sum / num_calculation
            print("Average of calculations: ", "{:.2f}".format(average))
            # built in break to not display menu and exit loop
            catchall_break = int(input("Enter Menu Selection: "))
            if catchall_break == 0:
                print("Thanks for using this calculator. Goodbye!")
                break
    # exit loop
    elif selection == 0:
        print("Thanks for using this calculator. Goodbye!")
        break
    # error handling of invalid selection made in menu
    else:
        print("Error: Invalid selection!")
        catchall_break = int(input("Enter Menu Selection: "))
        if catchall_break == 0:
            print("Thanks for using this calculator. Goodbye!")
            break

    # average for total and calculations
    total_sum += current_result
    num_calculation += 1
