var1 = input("Enter the value of var1 : ")
var2 = input("Enter the value of var2 : ")

print("var 1 :",var1,"type :",type(var1))
print("var 2 :",var2,"type :",type(var2))

print("----------------------------------")
var1 = float(var1)
var2 = float(var2) 

print("var 1 :",var1,"type :",type(var1))
print("var 2 :",var2,"type :",type(var2))
# arithmetic Oper +,-,*,/,//,**,%
# Comparistion oper ==,<=,>=,!=
# logincal oper AND,OR,NOT
# assigmrnt oper +=,-=,*=
print("add ans : ", var1 + var2)
print("mul ans : ", var1 * var2)
print("sub ans : ", var1 - var2)
print("div ans : ", var1 / var2)
print("reminder ans : ", var1 % var2)
print("exp ans : ", var1 ** var2) #5**3 ==> 5*5*5
print("floar div ans : ", var1 // var2)