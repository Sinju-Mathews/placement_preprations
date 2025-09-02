# Check if a number is divisible by 3 and 5.
try:
    num= int(input())
    print("is divisible by 3 and 5" if (num%5==0 and num%3==0) else "is not divisible by 3 and 5")
except:
    print("enter a valid integer number")