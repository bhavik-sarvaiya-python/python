# Technician Costing and Pricing 


technician_salary = input("Enter technician daily salary : ")
working_hours = input("Enter working hours per day : ")
duration = input("Enter hours worked : ")

travel_cost = input("Enter travel expenses : ")
spare_parts = input("Enter spare parts cost : ")
miscallanous_cost = input("Enter other expenses : ")

profit_margin = input("Enter profit margin : ")

TS = float(technician_salary)
WH = float(working_hours)
D = float(duration)
TC = float(travel_cost)
SP = float(spare_parts)
MC = float(miscallanous_cost)
PM = float(profit_margin)



hourly_cost = TS / WH

labour_cost = hourly_cost * D

#  total cost
total_cost = labour_cost + TC + SP + MC

# Profit
profit = total_cost * PM / 100
customer_price = total_cost + profit
# String fromat
# f"String" fromating
print("              ")
print("Total Cost ",total_cost)
print("Profit {}",profit)
print(f"Customer quot Price = total cost: {total_cost} + profit {profit} = final price : ",customer_price)