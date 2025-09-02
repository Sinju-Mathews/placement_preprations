#Check if a number is a multiple of 7.
try:
    num= int(input())
    print(" is not a multiple of 7" if num%7 else " is a multiple of 7")
except:
    print("enter a valid integer number")