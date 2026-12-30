def solve():
    n=input()
    n2=input()
    arr1=list(map(int,n2.split()))
    # print(type(arr1))
    # print(arr1)
    arr1.sort()
    total=sum(arr1)
    count=0
    first_half=0
    for x in arr1[::-1]:
        first_half+=x
        count+=1
        if total-first_half<first_half:
            print(count)
            return
        
solve()