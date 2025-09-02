# Answer: Use set to track seen and duplicates list.

# Test: [1,2,3,2,4,3] → [2,3]

def duplicates(lst):
    # for x in set(lst):
    #     if x in lst:
    #         lst.remove(x)
    # return list(set(lst))
    uni={}
    dup={}
    for x in lst:
        if x in uni:
            dup.add(x)
        else:
            uni.add(x)
    return dup

print(duplicates([1,2,3,3,2,4,3]))