"""
if (condition) :
    body
"""

val = 1

if (val == 1) :
    print("this is equal  value.")

"""
if (condition) :
    body
else:
    body    
"""    

if (val%2 == 0) :
    print("This is a even number")
else:
    print("This is odd number")

"""
if (condition) :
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
percentage = 102 
if percentage >= 35 and percentage<60:
    print("pass class")
elif percentage >= 60 and percentage<70:
    print("first calss")
elif percentage >= 70 and percentage<100:
    print("Excelent")
else:
    print("fail")   

"""
# nested if else....
if (condition):
    if (condition):
      body...
    else:
      body....
else:
    if (condition):
          body...
        else:
          body....
         
"""     

age = 25
if (age>=18):
    val = input("Have you first time voater? say in Y / N : ")
    if (val == "Y"):
        print ("This is frist time voater")
    else:
      ask = input("Homany time you have give a voate?")
      print (f"user give this no if time voate {ask}.")
else:
    print("your are not eligible for vote.")        
