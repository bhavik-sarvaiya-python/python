import keyword

print("list of keywords = ",keyword.kwlist[:2])
print("count = ",len(keyword.kwlist))

print(keyword.iskeyword("i"))


# frist_name = input("Enter the Frist name : ")
# last_name = input("Enter the Last name : ")

# print (frist_name + " " + last_name)

val1 = input("Enter the value 1 : ")
val2 = input("Enter the value 2 : ")

print ("val1 =",type(val1))
print ("val2 =",type(val2))
val1 = int(val1)
val2 = int(val2)
ans = val1 + val2
print ("-----after convert to int------")
print ("val1 =",type(val1))
print ("val2 =",type(val2))

print( "ans  = ",ans ) # 30 ,ans = 30, 1020

"""
def function_name (argument) :
    body
    retrun val;
"""

def add_data():
    return 10+30;
call = add_data()
print(call)    