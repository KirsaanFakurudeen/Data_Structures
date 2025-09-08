x = int(input("Enter an integer: "))

string_x = str(x)

reverse_str_x = string_x[::-1]

if string_x == reverse_str_x:
    print("True")   
else:
    print("False")  
