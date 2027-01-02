import sys
input = sys.stdin.readline
 
def solve():
    n,k=map(int,input().split())
    arr=list(map(int,input().split()))
 
    arr.sort()
    start=arr[n//2]
    end=arr[n//2]+k
    ans=arr[n//2]
    while start<=end:
        mid=start+(end-start)//2
        val=check(arr,mid,k,n)
        if val:
            ans=mid
            start=mid+1
        else:
            end=mid-1
    print(ans)
    return         
 
def check(arr,mid,k,n):
    count=0
    for i in range(n//2,n):
        if arr[i]>mid:
            return True
        count+=abs(mid-arr[i])
        if count>k:
            return False
    return True    
 
 
solve()