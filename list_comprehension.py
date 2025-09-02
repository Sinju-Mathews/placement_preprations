# Sample Input
# 1
# 1
# 1
# 2

# Sample Output 0[[0, 0, 0], [0, 0, 1], [0, 1, 0], [1, 0, 0], [1, 1, 1]]

x=1
y=1
z=1
n=2

lst= [[i,j,k] for i in range(x+1) for j in range(y+1) for k in range(z+1) if i+j+k!=n]
print(lst)