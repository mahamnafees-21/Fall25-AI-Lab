def calculator():
    print("Welcome to Simple Calculator")
    print("Use + , - , × , ÷ , ( ) in your expression")
    print("Type 'exit' to quit\n")

    while True:
        expr = input("Enter expression: ")

    
        if expr.lower() == "exit":
            print("Goodbye!")
            break

    
        expr = expr.replace("×", "*")
        expr = expr.replace("÷", "/")

        
        fixed = ""
        for i in range(len(expr)):
            if i > 0 and expr[i] == "(" and expr[i-1].isdigit():
                fixed += "*" + expr[i]
            else:
                fixed += expr[i]

        
        try:
            result = eval(fixed)
            print("Result =", result, "\n")
        except:
            print("Invalid Expression! Try again.\n")



calculator()
