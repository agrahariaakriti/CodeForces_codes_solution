import sys
input=sys.stdin.readline
 
def solve():
    n=int(input())
 
    arr1=list(map(int,input().split()))
    prefix_sum_bfr=[0]*(n+1)
    
    sum1=0
    for i in range(1,n+1):
        sum1+=arr1[i-1]
        prefix_sum_bfr[i]+=sum1
 
    arr1.sort()
 
    sum1=0    
    prefix_sum_afr=[0]*(n+1)
    for i in range(1,n+1):
        sum1+=arr1[i-1]
        prefix_sum_afr[i]+=sum1
 
 
 
    m=int(input())
    for i in range(m):
        arr2=list(map(int,input().split()))
        start=arr2[1]
        end=arr2[2]
        if arr2[0]==1:
            print(prefix_sum_bfr[end]-prefix_sum_bfr[start-1])
        else:
            print(prefix_sum_afr[end]-prefix_sum_afr[start-1])
    
 
solve()                