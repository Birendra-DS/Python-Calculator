# 🚀 Today I am going to make a calculator program using python language

def add(x,y):       # Function for addition
    return (x+y)
def sub(x,y):       # Function for subtraction
    return (x-y)    # since subtraction is negative too
def Mul(x,y):       # Function for multiplication
    return (x*y)
def Div(x,y):       # Function for division
    return (x/y) if y != 0 else "zero division error"

history = []    # This is use to track history of our calculations


# ____________Main program____________
print("__🙏Welcome to the world best precise calculator___")
print("1.Addition (➕)")
print("2.Subtraction(➖)")
print("3.Multipication( ✖️ )")
print("4.Division(➗)")

#ch = (input("Enter your choice (➕ ➖ ✖️  ➗(/)):"))

while True:    # this is use to keep our program run until user want to quit
    ch = (input("\nEnter your choice (➕ ➖ ✖️  ➗(/)), h for history or q for quit:"))
    if ch.lower() == "q":
        print("Thanks for using our calculator")
        print("👋Good bye! see youe again💞")
        break

    if ch.lower() == "h":
        if history:
            print("🤔 History of your calculation")
            for i,record in enumerate(history,start = 1): # It is used to track the order of our calcuations
                                                          # start = 1 ensure that i starts from 1, else it starts from 0 by default
                print(f"{i}➡️ You did this --> {record}")
        else:
            print("No calculation yet")
        continue            # it is used to continue our calculations after getting history
        

    if ch in ("+","-","*", "/"):    
        while True:  # this loop is use to make sure that user input number only not string or any other character
            try:    # Try to convert user input into number
                x = float(input("Enter 1st number:"))
                y = float(input("Enter 2nd number:"))
                break
            except ValueError:   # if user input is not number then it will raise ValueError:
                print(" ❌ Invalid Input. Please try again and make sure you entered number ")
                
 # Proceed with calculation here after valid x and y     
        if ch == "+" :
            ans = (add(x,y))
            print(f"{x} + {y} = {ans}")   
            history.append(f"{x} + {y} = {ans:.2f}")
        elif ch == "-":
            ans = (sub(x,y))
            print(x,"-", y,'=',ans)
            history.append(f"{x} - {y} = {ans:.2f}")
        elif ch == "*":
            ans = (Mul(x,y))
            print(x,'*',y, '=', ans)
            history.append(f"{x} * {y} = {ans:.2f}")
        elif ch == "/":
            if y == 0:
                print("❌ Division by zero is not possible.")
            else:
                ans = (Div(x,y))
                print(x,'/',y,'=',ans) 
                history.append(f"{x} / {y} = {ans:.2f}")  

    else:   
        print("❌Invalid choice. Please choose correct choice")
        continue       # it prevents the code to continue further when choice input is invalid
                        # if we use break then it ends the loop
    
    # Now ask from the user whether you want to do more calcuation(Let's write code for this)
    while True:
        print("\n⁉️___Do you want to do more calculation?___⁉️")
        want = input("Enter your choice(Yes/No):").strip().lower()  # .strip() is used to remove any leading or trailing whitespace characters
        if want.lower() in("yes","y"):
            break   # it break the inner loop and continue the calculation
        elif want.lower() in ("no","n"):
            print("👋Goodbye, see you again!")
            exit()  # it will exit from the program
        else:
            print("❌ Invalid input. Please enter Yes or No.")
            continue  # it will continue the inner loop until user enter valid input
    