a=input()
li=[]
for ch in a:
    if ch not in li:
        li.append(ch)
ma=list(map(ord,li))
print(sum(ma),"using ma")
tot=0
for val in li:
    tot=tot+ord(val)
print(tot)