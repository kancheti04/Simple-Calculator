import sys
import addition
import subtraction
import multiplication
import division
import modulus
operations=(
    "1.Addition\n",
    "2.Subtraction\n",
    "3.Multiplication\n",
    "4.Division\n",
    "5.Modulus Division\n"
    "6.Exit"

)
if __name__=="__main__":
    print("Welcome to Simple Calculator,It will do two number operations")
    while True:
        print(*operations)
        choice=int(input("Please select your operation: "))
        if(choice==1):
            num1=int(input("Enter number 1: "))
            num2=int(input("Enter number 2: "))
            print(addition.add(a=num1,b=num2))
        elif(choice==2):
            num1=int(input("Enter number 1: "))
            num2=int(input("Enter number 2: "))
            print(subtraction.sub(a=num1,b=num2))
        elif(choice==3):
            num1=int(input("Enter number 1: "))
            num2=int(input("Enter number 2: "))
            print(multiplication.mul(a=num1,b=num2))
        elif(choice==4):
            num1=int(input("Enter number 1: "))
            num2=int(input("Enter number 2: "))
            print(division.div(a=num1,b=num2))
        elif(choice==5):
            num1=int(input("Enter number 1: "))
            num2=int(input("Enter number 2: "))
            print(modulus.modulo(a=num1,b=num2))
        elif(choice==6):
            print("Exiting from calculator")
            sys.exit()
        else:
            print("Please select the operation between 1-6")
            sys.exit()