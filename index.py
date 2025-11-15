def add(a,b):
    return a + b
def subt(a,b):
    return a - b 
def multi(a,b):
    return a * b
def div(a,b):
    try:
       return a / b
    except  ZeroDivisionError:
       return "Division by zero is not allowed."
       
def calculator():
    print("Select operation:")
    print("1.Add")
    print("2.Subtract")
    print("3.Multiply")
    print("4.Divide")
    print("Type 'exit' to quit.\n")
    while True: 
        choice = input("Enter choice(1/2/3/4): ") 
        if choice != '1' and choice != '2' and choice != '3' and choice != '4' and choice != "exit":
             print("Invalid input. Please try again.")
             continue
        if choice == "exit":
           print("Goodbye!")
           break
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        if choice == '1':
             print(num1, "+", num2, "=", add(num1,num2))
        elif choice == '2':
             print(num1, "-", num2, "=", subt(num1,num2))
        elif choice == '3':
             print(num1, "*", num2, "=", multi(num1,num2))
        elif choice == '4':
             print(num1, "/", num2, "=", div(num1,num2))
        else:
             print("Invalid input")  


calculator()
