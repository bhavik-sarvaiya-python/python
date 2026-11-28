# Arithmetic Operation +,-,*,/,**,//,%
# Logical AND,OR,NOT
# realtoin op <,>,<=,>=,==,!=
# Bitwise  &,|,~,^,<<,>>
# Assigment op +=,-=,*=,/= 

# Arithmetic Operation +,-,*,/,**,//,%

print("-----------Arithmetic---------------")
a = 5
b = 3 

print ("add = ", a+b)
print ("sub = ", a-b)
print ("mul = ", a*b)
print ("div = ", a/b)
print ("remindore value = ", a%b) #5/3=2
print ("floor div = ", a//b) #5/3 =1
print ("exp = ", a**b) #5**2 = 25

# realtoin op <,>,<=,>=,==,!=
print("-----------realtoin---------------")
a = 3
b = 3 
print("a =",a)
print("b =",b)
print("a < b", a<b)
print("a <= b", a<=b)
print("a >= b", a>=b)
print("a > b", a>b)
print("a == b", a==b)
print("a != b", a!=b)

# Assigment op +=,-=,*=,/=
print("-----------Assigment---------------")
a = 10
a +=5
#a = a + 5 
#a = 10 +5 =15
print("a += ",a , " Type =", type(a)," ==> ",id(a) )

a *=5
print("a *= ",a, " Type =", type(a)," ==> ",id(a))

a /=5
print("a /= ",a, " Type =", type(a)," ==> ",id(a))

a -=5
print("a -= ",a, " Type =", type(a)," ==> ",id(a))
print(id.__doc__)
print(type.__doc__)


