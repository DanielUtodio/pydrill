
myList = [9,8,10,6,2,2,2,0]
myList.sort()
print(myList)

myList.sort(reverse=True)
print(myList)


max(myList)

dup = []
for i in myList:
    if i not in dup:
        dup.append(i)

print(dup)

missing = []
for i in range(min(myList),max(myList)+1):
    
    if i not in myList:
        missing.append(i)

        
print(f"missing: {missing}")


dup = []
for i in myList:
    if i not in dup:
        dup.append(i)

print(dup)

dup = []
for i in myList:
    if i not in dup:
        dup.append(i)

print(dup)

# missing = []
# for i in range(min(myList), max(myList)+1):
    
#     if i not in myList:
#         missing.append(i)

# print(f"missing: {missing}")
missing
# print

missing = []
for i in range(min(myList), max(myList)+1):
    if i not in myList:
        missing.append(i)

print(f"Missing number: {missing}")