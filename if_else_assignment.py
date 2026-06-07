# QUESTIONS :

# Example 1: Write a program to check given no is positive. (Only if-statement)
# num=int(input("Enter any no : "))
# if num>0 :
#     print(f'Given {num} is positive')

# Example 2: Write a program to check given no is positive or negative. (Onlyif-else statement)
# num=int(input("Enter any no : "))
# if num>=0 :
#     print(f'Given {num} is positive')
# else :
#     print(f'Given {num} is negative')

# Example 3: Write a program to check given no is positive, negative or Zero. (Only if-elif-else statement)
# num=int(input("Enter any no : "))
# if num>0 :
#     print(f'Given {num} is positive')
# elif num<0 :
#     print(f'Given {num} is negative')
# else :
#     print(f'Given {num} is zero')

# Example 4: Write a program to swap two variables without using third variable.
# a=int(input("Enter 1st no : "))
# b=int(input("Enter 2nd no : "))
# a,b=b,a
# print("a =",a)
# print("b =",b)

# Example 5: Write a program to swap two variables using third variable.
# a=int(input("Enter 1st no : "))
# b=int(input("Enter 2nd no : "))
# c=a
# a=b
# b=c
# print("a =",a)
# print("b =",b)

# Example 6: Write a program to swap two variables using using Addition and Subtraction.
# a=int(input("Enter 1st no : "))
# b=int(input("Enter 2nd no : "))
# a=a+b
# b=a-b
# a=a-b
# print("a =",a)
# print("b =",b)

# Example 9: Write a program to find squre root of given no.
# num=float(input("Enter any no : "))
# sqrt=num**2
# print(f'Given {num} of square is {sqrt}')

# Example 10: Write a program to find largest no among the three inputs numbers.
# a=int(input("Enter 1st no : "))
# b=int(input("Enter 2nd no : "))
# c=int(input("Enter 3rd no : "))
# if a>b and a>c :
#     print(f'Given {a} is greater')
# elif b>a and b>c :
#     print(f'Given {b} is greater')
# else :
#     print(f'Given {c} is greater')

# Example 11: Write a program to find area of triangle. (1/2* height*base)
# height=float(input("Enter any no : "))
# base=float(input("Enter any no : "))
# area=1/2*height*base
# print(f'Area of Triangle :',area)

# Example 12: Write a program to find area of square.
# side=float(input("Enter any no : "))
# area=side**2
# print("Area of square :",area)

# Example 13: Write a program to find given year is leap year or not.
# year=int(input("Enter any year : "))
# if year%400==0 or year%4==0 and year%100!=0 :
#     print(f'Given {year} is leap year')
# else :
#     print(f'Given {year} is not a leap year')

# Example 14: WAP to take circle radius from user and calculate area of circle.
# radius=float(input("Enter any no : "))
# area=3.14*radius*radius
# print("Area of Circle :",area)

# Example 15: WAP to take length and width from user and calculate area of rectangle.
# length=float(input("Enter a no : "))
# width=float(input("Enter a no : "))
# area=length*width
# print("Area of rectangle :",area)

# Example 16: WAP to take side length from user and calculate area of squar.
# side=float(input("Enter any no : "))
# area=side**2
# print("Area of square :",area)

# Example 17: WAP to take marks value from user and show their total marks, percentage and division.
# m1=int(input("Enter your marks : "))
# m2=int(input("Enter your marks : "))
# m3=int(input("Enter your marks : "))
# m4=int(input("Enter your marks : "))
# m5=int(input("Enter your marks : "))
# total=m1+m2+m3+m4+m5
# print("Total =",total)
# percentage=total/5
# print("Percentage =",percentage)
# if percentage>=70 :
#     print("First division")
# elif percentage>=50 :
#     print("Second division")
# elif percentage>=33 :
#     print("Third division")
# else :
#     print("Fail")

# Example 18: WAP to check given number is even or odd.
# num=int(input("Enter any no : "))
# if num%2==0 :
#     print(f'Given {num} is even')
# else :
#     print(f'Given {num} is odd')

# Example 19: WAP to check given year is leep year or not.
# year=int(input("Enter any year : "))
# if year%400==0 or year%4==0 and year%100!=0 :
#     print(f'Given {year} is leap year')
# else :
#     print(f'Given {year} is not a leap year')

# Example 20: WAP to take account type from user and check bank account type.
# account=input("Enter your account type : ")
# if account=='saving' :
#     print("Saving account")
# elif account=='current' :
#     print("Current account")
# else :
#     print("Invalid account type")

# Example 21: WAP to ATM withdrawal.
# balance = int(input("Enter balance: "))
# withdraw = int(input("Enter withdrawal amount: "))
# if withdraw <= balance:
#     balance = balance - withdraw
#     print("Withdrawal Successful")
#     print("Remaining Balance =", balance)
# else:
#     print("Insufficient Balance")

# Example 22: WAP to take balance from user and notify Minimum Balance Penalty.
# balance = int(input("Enter balance: "))
# if balance < 1000:
#     print("Minimum Balance Penalty Applied")
# else:
#     print("No Penalty")

# Example 23: WAP to take role from user and check what services they access.
# role = input("Enter role: ")
# if role == "admin":
#     print("Access to all services")
# elif role == "manager":
#     print("Access to management services")
# elif role == "user":
#     print("Access to user services")
# else:
#     print("Invalid Role")

# Example 24: WAP to take loan_type from user and check loan interest rate based on loan type.
# loan_type = input("Enter loan type: ")
# if loan_type == "home":
#     print("Interest Rate = 8%")
# elif loan_type == "car":
#     print("Interest Rate = 10%")
# elif loan_type == "education":
#     print("Interest Rate = 5%")
# else:
#     print("Invalid Loan Type")

# Example 25: WAP to take marks value from user and show their total marks, percentage and division.
# m1=int(input("Enter your marks : "))
# m2=int(input("Enter your marks : "))
# m3=int(input("Enter your marks : "))
# m4=int(input("Enter your marks : "))
# m5=int(input("Enter your marks : "))
# total=m1+m2+m3+m4+m5
# print("Total =",total)
# percentage=total/5
# print("Percentage =",percentage)
# if percentage>=70 :
#     print("First division")
# elif percentage>=50 :
#     print("Second division")
# elif percentage>=33 :
#     print("Third division")
# else :
#     print("Fail")