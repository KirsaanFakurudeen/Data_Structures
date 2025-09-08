n = int(input("Enter an integer: "))

product = 1
digit_sum = 0

temp = n  
while temp > 0:
    digit = temp % 10         
    product *= digit          
    digit_sum += digit        
    temp //= 10               

result = product - digit_sum
print("Result:", result)
