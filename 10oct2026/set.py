a=[10,20,30,40,50,60]
k=500
n=len(a)
k=k%n
sec=a[n-k: : ]
first=a[0:n-k: ]
print(sec+first)