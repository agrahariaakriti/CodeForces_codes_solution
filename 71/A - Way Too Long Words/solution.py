n=int(input())
for i in range(n):
    word=input()
    n=len(word)
    if n>10:
        print(word[0]+str(n-2)+word[n-1])
    else:
        print(word)