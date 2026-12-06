val = "Maanish"

print("String = ",val)
print("type : ",type(val))
print("conver to lower case : ", val.lower())
print("conver to upper case : ",val.upper())
print(" index [0] : ",val[0])
print(" index [1] : ",val[1])
print(" index [2] : ",val[2])
print(" index [3] : ",val[3])
print(" index [4] : ",val[4])
print(" index [5] : ",val[5])

print("Total length = ",len(val))
ex = 'maanish@gmail.com'
print("count letter 'a' = ",ex.count('a'))
print("'gmail' replace to 'yahoo : '",ex.replace("gmail","yahoo"))
print(val[2:5])
print(ex[::-1])

## String fromate
name = "Mayur"
age = 25
percentage = 78.5
#String = %s
#decimal = %d
#float = %f
#Normal older way
print("name : %s, age : %d, percentage : %0.1f"%(name,age,percentage))
#String .format method
print("name : {}, age : {}, percentage : {}".format(name,age,percentage))
#f-string
print(f"name : {name}, age : {age}, percentage : {percentage}")