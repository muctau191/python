with open("tong.inp") as f2:
     n=int(f2.read())
     print(n)
tong= 0
for i in range(1,n+1):
    print(i)
    print(1/(i**2))
    tong=tong+1/(i**2)
print(round(tong,2))

s=str(round(tong,2))
s=s.replace('.',',')
with open("tong.out","w") as out:
    out.write(s)
t= open ("tong.out","r")
print(t.read())
t.close()