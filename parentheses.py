# Test: "([])" → True, "(]" → False


string = "([]])"
stack = []
pairs = {')': '(', ']': '[', '}': '{'}

for c in string:
    if c in pairs.values():
        stack.append(c)
    elif c in pairs and stack and stack[-1] == pairs[c]:
        stack.pop()
    else:
        print("not valid")
        break
else:
    print("valid" if not stack else "not valid")
 