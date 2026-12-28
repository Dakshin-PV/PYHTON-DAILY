# Write a Python function that accepts two integer numbers. If the product of the two numbers is less than or equal to 1000, return their product; otherwise, return their sum.
def sum_product(a,b):
    product = a * b
    sum = a + b
    if product<=100:
        return product
    else:
        return sum
value1 = sum_product(10,5)
value = sum_product(10,50)
print(value1)
print(value)