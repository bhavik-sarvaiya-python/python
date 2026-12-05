p = float(1000000)
r = float(8)/100/12
n = float(10)*12

def calculate_emi(p,r,n):
    ans = p*r*(1+r)**n/((1+r)**n - 1)
    return ans

ans = calculate_emi(p,r,n)
print(f"loan amount= {p} ,ROI ={r}%, year ={n} and emi = {ans}")

p = float(1000000)
r = float(5)/100/12
n = float(10)*12

ans = calculate_emi(p,r,n)
print(f"loan amount= {p} ,ROI ={r}%, year ={n} and emi = {ans}")

p = float(1000000)
r = float(5)/100/12
n = float(5)*12

ans = calculate_emi(p,r,n)
print(f"loan amount= {p} ,ROI ={r}%, year ={n} and emi = {ans}")