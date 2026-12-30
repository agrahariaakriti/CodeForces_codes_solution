import sys
input = sys.stdin.readline
def solve():
    s=input()
    prefix_sum=[0]*len(s)
    for i in range(1,len(s)):
        if s[i]==s[i-1]:
            prefix_sum[i]=prefix_sum[i-1]+1
        else:
            prefix_sum[i]=prefix_sum[i-1]            
    n_queries=int(input())
    for i in range(n_queries):
        l,r=map(int,input().split())
        print(prefix_sum[r-1]-prefix_sum[l-1])
 
solve()
 