def solve():
    s=input().split()
    # print(s)
    st=[]
    max_seq=0
    count=0
    for x in s[0]:
        if x=="(":
            st.append("(")
        elif  x==")" and st:
            st.pop()
            count+=2
        max_seq=max(max_seq,count)
    print(max_seq)
    return            
 
solve()   