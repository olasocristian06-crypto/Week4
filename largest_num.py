def number(num1,num2,num3):
    return max(num1,num2,num3)
   
num1 = int(input("Enter First number: "))
num2 = int(input("Enter Second number: "))
num3 = int(input("Enter Third number: "))
    
biggest_num = number(num1,num2,num3)
print(f"The Largest Number is:",biggest_num)
