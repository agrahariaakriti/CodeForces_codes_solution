import sys
input=sys.stdin.readline
def solve():
    n,k=map(int,input().split())
    arr=list(map(int,input().split()))
    ans=0
    window=0
    window+=sum(arr[:k])
    best=window        
    for r in range(k,n):
        window+=arr[r]-arr[r-k]
        if window<best:
            best=window
            ans=r-k+1
    print(ans+1)
solve()