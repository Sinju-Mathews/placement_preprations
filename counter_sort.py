from collections import Counter
string='tree'
print("".join(sorted([k*v for k,v in Counter(string).items()])))