# power of two
num=17
binary_string=str(bin(num))
c=binary_string.count('1')
if c==1:
    print("power of two")
else:
    print("not a power of two")