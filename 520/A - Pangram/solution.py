def solve():
    n=input()
    s=input()
    if int(n)<26:
        print("NO")
        return
    if len(set(s.lower()))<26:
        print("NO")
    else:
        print("YES")
 
solve()
    