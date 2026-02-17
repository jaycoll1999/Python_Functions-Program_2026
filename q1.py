# 1. Write a program that finds the greatest of 3 numbers. Pass the number as the argument.

def greter(num1,num2,num3):
    
    if num1>num2 and num1 >num3:
        print(f"num1 is greater number {num1}")
    elif num2>num3 and num2>num1:
        print(f"num2 is greater number {num2}")
    else:
        print(f"num3 is greater number {num3}")        

num1=int(input("enter a num1 :"))
num2=int(input("enter a num2 :"))
num3=int(input("enter a num3 :"))

greter(num1,num2,num3)

# 5. Write a program to take the input of a number from 1 to 12 and print the corresponding month as a response.