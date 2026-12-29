def solve():
    n=int(input())
    for i in range(n):
        helper()
 
def helper():
    word=input()
    if len(word)<=10:
        print(word)
    else:
        ind=len(word)
        print(word[0]+str(len(word)-2)+word[ind-1])
 
solve()