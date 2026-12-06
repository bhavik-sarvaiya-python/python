"""
I want to calculate loan emi
Loan Amount : 10,00,000 ,rate in intrest : 8%, duration : 10 year

          EMI  = P*R*(1+R)^N / (1+R)^N - 1
"""

loan_principal_amt = input("enter the loan amount : ") # Loan Principal
rate_of_intrest = input("enter the ROI : ") # 7.5, 8, 9.25
no_of_year = input("enter the number of year : ") # Number of year

principal_amt = float(loan_principal_amt)
intrest_rate = float(rate_of_intrest)/100/12
year = int(no_of_year) * 12


ans = (principal_amt*intrest_rate*(1+intrest_rate)**year)/((1+intrest_rate)**year - 1)

print("emi amount :",ans)