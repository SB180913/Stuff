callouts = int(input())
names = []
count = 0
while count <= callouts:
    ans = str(input())
    names.append(ans)
    count += 1
for i in names:
    if i == "present!":
        i + 1
    if i + 1 != "Present!":
        print(i)
        
    



