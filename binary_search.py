# Answer: Classic mid-pointer search.​
# Test: [1,3,5,7], 5→ index 2​

def bin_search(lst,x,first,last):
    mid=(first+last)//2
    if first>=last:
        return -1
    else:
        if lst[mid]==x:
            return mid
        elif lst[mid]>x:
            return bin_search(lst,x,first,mid-1)
        else:
            return bin_search(lst,x,mid+1,last)

lst=[1,3,5,7]
x=7
print(bin_search(lst,x,0,len(lst)))