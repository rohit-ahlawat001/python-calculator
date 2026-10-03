# cresting the program for the exctption handlingDivisible by Zero

# def checkDivisionError(a, b):
#     c = None
#     try:
#         c = a/b
#     except ZeroDivisionError:
#         raise ZeroDivisionError("Kindly enter the vlaid values")
#     finally:
#         print(c)
#         return c
    
# checkDivisionError(10, 2)

# def throwError(valOne, valTwo):
#     valThree = None
#     try:
#         valThree = valOne / valTwo
#         print(valThree)
#         return valThree
#     except ZeroDivisionError:
#         raise ZeroDivisionError("Kindly add the valid number")
    
# throwError(5, 0)

# Creating program for checking the Value Error
value_one = input("Enter the first value: ")
value_two = input("Enter the second value: ")

try:
    result = int(value_one) + int(value_two)
    print("The sum of the two values is:", result)
except ValueError:
    print("Invalid input! Please enter numbers only.")