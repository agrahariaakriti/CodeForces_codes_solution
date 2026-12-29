def solve():
    n=int(input())
    if n<=2:
        return "No"
    if n%2==0:
        return "YES"
    else:
        return "NO"
 
print(solve())    