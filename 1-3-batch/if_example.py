"""
if (condition) :
    body
"""
val = 18
if (val == 10):
    print("Both are equal value")

"""
if (condition):
    body
else:
    body    
"""    
val = 11

if(val%2 == 0) :
    print("This is even number")
else:
    print("This is odd number")

"""
if(condition):
    body
elif(condition):
    body
elif(condition):
    body
elif(condition):
    body
    .
    .
    .
else:
    body                
"""    

percentage = 75

if(percentage>=35 and percentage<60):
    print("pass class")
elif (percentage>=60 and percentage<70):
    print("Frist class")
elif (percentage>=70 and percentage<=100):
    print("Excelent")
else :
    print("fail")

"""
if (condition) :
   if (condition) :
     body
   else:
     body
else :
    if (condition) :
         body
       else:
         body       
"""

age = 12

if(age>=18):
    if(age == 18):
        print("This is frist time volter.")
    else:
        val = input("How many time you gave vote?")
        print(f"you give vote {val} time.")
else:
    cal = 18 - age
    print(f"After {cal} year you can vote.")        


print("|*|"*20)