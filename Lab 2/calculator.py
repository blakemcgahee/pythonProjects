# Enter first and second operand variables as float types
num1 = float(input("Enter first operand: "))
num2 = float(input("Enter second operand: "))

# Drop line
print("")

# Print calculator menu
print("Calculator Menu")
print("---------------")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("")

# Prompt and set selection variable
op_selection = int(input("Which operation do you want to perform? "))

# Limit input to throw error
if op_selection < 1 or op_selection > 4:
    # If values are outside limit, throw error
    print("")
    print("Error: Invalid selection! Terminating program.")

else:
    # Perform selection arithmetic
    results = ""
    if op_selection == 1:
        results = (num1 + num2)
    elif op_selection == 2:
        results = (num1 - num2)
    elif op_selection == 3:
        results = (num1 * num2)
    elif op_selection == 4:
        results = (num1 / num2)
    # Drop line and print
    print("")
    print("The result of the operation is " + str(results) + ". Goodbye!")

