myList = [6, 7, 2, "str", "Peter", [4, 6, 8]]

rev = myList[4][::-1].lower()
# print(rev)

# print(myList)

newNum = 473
stringedNum = str(newNum)
stringList = []
for c in stringedNum:
    stringList.append(c)

print(stringList)
reversedNum = int("".join(reversed(stringList)))
print(reversedNum)


"write a function that divides, dividend is fixed, divisor is user input"
fixedDividend = 7
def divider():
    divisor = int(input("Enter your divisor: "))
    return f"your result is {fixedDividend / divisor}"

print(divider())