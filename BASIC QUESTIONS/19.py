income = 40000
tax = 0
if income <= 10000:
    tax = 0
elif income <=20000:
    tax = (income-10000) * 10/100
else:
    tax = (10000)*10/100
    tax += (income-20000)*20/100