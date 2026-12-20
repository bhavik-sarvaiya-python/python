"""
loop: 
1) for
for variable in collection :
    body

*
**
***
*****
******

     *
    * *
   * * *
  * * * * 
 * * * * * 

     *
    **
   ***
  **** 
 ***** 
 
"""
var = input("Enter the table value : ")
n = int(var)

"""
def name_of_funaction ( argument1,...n):
    body
    return 
"""

def calculate(n):
    for i in range(1,11):
        print(n,"x",i," = ",(n*i))

calculate(n) #call funaction     

def add(a,b):
    return a+b

ans = add(5,6)
print("Ans = ",ans)



"""
Nested for loop:

for variable in collection :
    for variable in collection :
        body
"""

for i in range(1,6):   # row
    for j in range(1,6):  #cloum
        print("*",end=" ")
    print("")    
