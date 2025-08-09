def calculator():
    def add(n1, n2):
        return n1 + n2

    def subtract(n1, n2):
        return n1 - n2

    def divide(n1, n2):
        return n1 / n2

    def multiply(n1, n2):
        return n1 * n2

    operations = {
        "+": add,
        "-": subtract,
        "/":divide,
        "*": multiply,

    }
    continue_calculating = True
    num1 = int(input("What is the first number: "))
    for operation in operations:
        print(operation)
    operation_symbol = input("pick an operation from the line above: ")
    num2 = int(input("What is the second number: "))
    function = (operations[operation_symbol])
    answer_1 = function(n1=num1, n2=num2)
    print(f"{num1} {operation_symbol} {num2} = {answer_1}")
    while continue_calculating:
     continue_calculation = input(f"Type 'y' to continue calculating with {answer_1} or type 'n' to exit: ")
     if continue_calculation == "y":
         operation_symbol = input("pick an operation: ")
         function = (operations[operation_symbol])
         num_3 = int(input("What is the next number: "))
         answer_2 = function(n1=answer_1, n2=num_3)
         print(f"{answer_1} {operation_symbol} {num_3} = {answer_2}")
         answer_1 = answer_2
     elif continue_calculation == "n":
         continue_calculating = False






