"""
while condition:
    body
"""
var = int(input("Enter the number:"))
i = 1

while i<=10:
    print(var,"x",i," = ",(var*i))
    i+=1

"""
*
**
***
****
*****
****
***
**
*
"""   

i = 1

while i<= 5:
    print("*"*i)
    i+=1


i = 1
while i<=5:
    j = 1
    while j<=i:
        print(j,end="")
        j+=1    
    print("")
    i+=1    


