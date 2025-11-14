str = "Orangesi"
row=0
n = len(str)
while(row*(row+1)/2 < n):
    row+=1
total = row*(row+1)/2
extra = total - n
idx=0
for i in range(1,row):
    temp=""
    for j in range(0,i):
        temp += str[idx]
        idx += 1
    temp = temp[::-1]
    print(f"{temp}")


for i in range(0 , int(extra)):
    print("X",end="")
for j in range(0 , int(row - extra)):
    print(str[idx],end="")
    idx += 1




