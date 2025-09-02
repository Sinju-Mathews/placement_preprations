if __name__ == '__main__':
    grade={}
    for _ in range(int(input())):
        name = input()
        score = float(input())
        grade[name]=score
    m=min(grade.values())
    grade={name:sc for name,sc in grade.items() if sc!= m}
    sm=min(grade.values())
    for n,s in sorted(grade.items()):
        if s==sm:
            print(n)