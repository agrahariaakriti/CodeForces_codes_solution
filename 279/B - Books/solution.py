import sys
input= sys.stdin.readline
 
def solve():
    n,t=map(int, input().split())
    arr=list(map(int, input().split()))
    l=0
    r=0
    time=0
    max_count=0
    while r<len(arr):
        time+=arr[r]
        while time>t and l<=r:
            time-=arr[l]
            l+=1
        # count+=1
        max_count=max(r-l+1,max_count)
        r+=1    
    print(max_count)
    return
 
solve()
    