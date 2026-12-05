"""
I want to calculate loan EMI

total amout = 1000000 (princiapal) 
ROI = 8
year = 10

EMI = pr(1+r)^n/((1+r)^n -1)
"""

loan_amt = input("Enter the loan amount: ")
rate_of_intrest= input("Entnte the ROI: ")
year= input("Enter the the number of year: ")

p = float(loan_amt)
r = float(rate_of_intrest)/100/12
n = float(year)*12


#print("emi :",ans)

def calculate_emi(p,r,n):
    ans = p*r*(1+r)**n/((1+r)**n - 1)
    return ans

ans = calculate_emi(p,r,n)

print("ans =",ans)