def solve():
    n=int(input())
    total=0
    for i in range(n):
        total+=helper()
 
    print(total)    
 
 
def helper():
    n=input().split()
    # n=n.join("")
    # n=int(n)
    count=0
    for x in n:
        if x=='1':
            count+=1
        if count==2:
            return 1    
 
    return 0   
solve() 