#Check if a number is even or odd.
try:
    num= int(input())
    if num%2:
        print("odd")
    else:
        print("even")
except:
    print("enter a valid integer number")