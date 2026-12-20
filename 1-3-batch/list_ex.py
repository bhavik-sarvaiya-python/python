friute = ['banana','apple','mango','charry']

print(friute.index('banana')) #0
print(friute.index('apple'))  #1
print(friute.index('mango'))  #2 
print(friute.index('charry')) #3

friute.insert(2,'greps')
print("insert value at index [2] :",friute)

friute.append("green apple")
print("add new fruite :",friute)

friute.sort()
print("sort the list :",friute)

friute.pop()
print("pop list: ",friute)

friute.remove("charry")
print("remove charry list: ",friute)

