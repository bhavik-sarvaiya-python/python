"""
def function_name (argument) :
    body
    retrun val;
"""
a = 10
b = 20

def default_function():
    print("default function.....")

def add_data(a,b):
    print("function with argument....")
    c = a+b
    return c
print(default_function)

val = add_data(a,b)
print(val)    