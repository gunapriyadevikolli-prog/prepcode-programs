nums=[2,7,1,19,1,3]
tot=0
n=len(nums)
for i in range(0,n):
    cur=i+1
    if n%cur==0:
        tot=tot+nums[i]**2
print(tot)