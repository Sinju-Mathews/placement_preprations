#Check if a number is divisible by 5.
try:
    num= int(input())
    print("is not divisible by 5" if num%5 else "is divisible by 5")
except:
    print("enter a valid integer number")