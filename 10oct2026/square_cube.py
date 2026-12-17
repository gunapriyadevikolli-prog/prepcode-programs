n=int(input())
l=[int(input()) for i in range(n)]
ans=["pass" if val>=0 else "fail" for val in l]
print(ans)
