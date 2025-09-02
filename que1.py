#Check if a number is positive, negative, or zero.
try:
    num= float(input())
    if num:
        if num<0:
            print("negative")
        else:
            print("positive")
    else:
        print("zero")
except:
    print("enter a valid number")
    