for i in range(0,5):   # row
    #print("value of  i =",i)
    for j in range(0,i+1):  #cloum
        print("*",[i],[j],end=" ")
        #print("* ",end="")
    print("")    

for a in range(0,6):
    print("* "*a)

for x in range(5,0,-1):
    for y in range(0,x):
        print(" ", end="")
    for z in range(5-y):
        print("*",end="")    
    print("") 

n = 5
for i in range(1,n+1):
    for y in range(n-i):
        print(" ", end="")
    for z in range(i):
        print(" #",end="")    
    print("")        

var = [10,20,30,40,50]
for i in var:
    print(i)   

print("======print set ======")
var1 = {10,20,30,40,50}
for x in var1:
    print(x)             
print("======print tuple ======")
var1 = (10,20,30,40,50)
for x in var1:
    print(x) 
print("======print Dic ======")
var1 = {
        "name":"Manish",
        "age":25
        }

print(var1.keys())
print(var1.values())

for x in var1.keys():
    print(x)

for x in var1.values():
    print(x)   
    
     


var1 = [{
        "name":"Manish",
        "age":25
        },
        {
        "name":"Ramesh",
        "age":22
        }]

print(var1) 
for val in var1:
    #print(val.keys(),":",val.values())
    for key,val in zip(val.keys(),val.values()):
        print(f" {key} : {val}",end=",")
       
