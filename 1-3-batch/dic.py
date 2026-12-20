var = {
        "name":"Manish",
        "age":25
       }

print(var.keys())
print(var.values())

for x in var.keys():
    print(x)

for x in var.values():
    print(x)   

for key,val in zip(var.keys(),var.values()):
    print(f"{key} : {val}")  

dic = [{
        "name":"Atul",
        "age":28
       },{
        "name":"Shunil",
        "age":25
       },{
        "name":"Manish",
        "age":26
       }]       

for data in dic :
    for key,val in zip(data.keys(),data.values()):
        print(f"{key} = {val}",end=",")
    print(" ")    