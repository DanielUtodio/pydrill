value = 946
textValue = "56"

sumValue = int(textValue) + 4
# print(sumValue)

valueStr = str(value)
valueList = []

for i in range(0, len(valueStr)):
    valueList.append(int(valueStr[i]))

print(valueList)


splitedValue = ["9", "4", "6"]
highest = int(max(splitedValue))
print(f"highest value: {highest}")
emptylist= []

# listed=[]
# value=946
# stringVal = str(value)
# for s in range(0,len(stringVal)):
#     listed.append(stringVal[s])
#     print(stringVal[s])

                                        
numList = [9, 8, 2, 10, 2, 2, 2, 0]
numList.sort(reverse=True)

sec_highest = numList[1]
print(sec_highest)

removeDup = list(set(numList))
print(removeDup)

# removeDup = list(dict.fromkeys(numList))
# print("dict", removeDup)

# find missing numbers in list
full_rg = set(range(1, max(numList)+1))
missing = sorted(full_rg - set(numList))
print(missing)

# input list of names and sort them alphabetically
studentNames = []
entries = 5
for n in range(entries):
    name = input("Enter your name: ")
    studentNames.append(name)
    currentEntry = n+1
    print(f"entries: {currentEntry}/{entries}, Entries remaining: {entries-currentEntry}")
studentNames.sort()
print(f"student names rearranged:{studentNames}") 

