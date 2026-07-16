#Write a python program using if else statement to check if number inputted by user is even or odd
number = int(input("Enter a number: "))
if number % 2 == 0:
    print(f"{number} is an even number")
else:
    print(f"{number} is an odd number")

#Write a python program to check if a number is positive, negative or zero
x = float(input("Enter a number: "))
if x > 0:
    print("{x} is a positive number")
elif x < 0:
    print("{x} is negative number")
else:
    print("{x} is zero")

#write a pythoon program to check if a year is a leap year or not
year = int(input("Enter a year:"))
if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
    print(f"{year} is a leap year")
else:
    print(f"{year} is not a leap year")

#Write a python program to find the lowest number of three numbers
n1 = float(input("Enter first number:"))
n2 = float(input("Enter second number:"))
n3 = float(input("Enter third number:"))
if n1 <= n2 and n1 <= n3:
    print(f"{n1} is the lowest number")
elif n2 <= n1 and n2 <= n3:
    print(f"{n2} is the lowest number")
else:
    print(f"{n3} is the lowest number")

#Write a program to calculate electricity bill according to following criteria
#i. first 10 units then no charge
#ii. next 100 units - 5 rs per unit
#iii. next 200 units - 10 rs per unit
#Iv. Above this - 15 rs per unit

units = float(input("Enter the number of units consumed:"))
if units <= 10:
    bill = 0 
elif units <= 110:
    charge = (units - 10) * 5
    print(f"Your electricity bill is: {charge} Rs")
elif units <= 310:
    charge = (100 * 5) + (units - 110) * 10
    print(f"Your electricity bill is: {charge} Rs ")
else:
    charge = (100 * 5) + 200 * 10 + (units - 310) * 15
    print(f"Your electricity bill is: {charge} Rs ")

#Write a python program to print all natural numbers from 1 to 50 using a looping statement. Also find the sum of natural numbers 
sum = 0
print("Natural numbers from 1 to 50:")
for i in range(1, 51):
    print(i, end=" ")
    sum = sum + i
print(f"\n The sum of natural numbers from 1 to 50 is: {sum}")


#Write a python program to find the factorial of a number using a looping statement
num = int(input("Enter a number: "))
factorial = 1
if num < 0:
    print("Factorial is not defined for negative numbers")
elif num == 0 or num == 1:
    print(f"The factorial of {num} is 1")
else: 
    for i in range(2,num + 1):
        factorial = factorial * i
        print(f"The factorial of {num} is {factorial}")

#Write a python program to generate fibonacci series up to n terms using a looping statement
n  = int(input("Enter the number of terms:"))
a, b = 0,1
print("Fibonacci series: ")
for i in range(n):
    print(a)
    a, b = b, a + b

#Write a python program to read marks of 4 subjects of 5 students and average marks of each student using. Also print the message if average is greater than 50 they are pass 
num_students = 5
num_subjects = 4
for i in range(num_students): 
    print(f"Enter marks for student {i + 1}:")
    total_marks = 0 
    for j in range(num_subjects):
        marks = float(input(f"subject {j + 1}:"))
        total_marks += marks
    average_marks = total_marks / num_subjects
    print(f"Average marks for student {i + 1}: {average_marks}")
    if average_marks > 50:
        print("Congratulations! You have passed.")
    else:
        print("fail")

#Write a python program  to find prime numbers between 1 and 100 using a looping statement
print("Prime numnbers from 1 to 100:")
for num in range(1, 101):
    if num > 1:
        for i in range(2,num):
            if num % i == 0:
                break
        else: 
            print(num)

#Write a Python program to create an array of double data type using this array create another array whose elements are three times that of the elements of the first array. perform slicing and indexing of arrays. Demonstrate various methods of arrays demonstrate various methods of array class.
import array

original_array = array.array('d', [1.0,2.0,3.0,4.0,5.0])
tripled_array = array.array('d', [3 * x for x in original_array])

print("Original array:", original_array)
print("Tripled array:", tripled_array)

#print hello world
print("Hellom World!")

#Calculate a student's percentage and assign a grade.
student_name = input("Enter the student's name: ")
marks_obtained = float(input("Enter the marks obtained: "))
total_marks = 100  # Assuming total marks is 100    
percentage = (marks_obtained / total_marks) * 100   

if percentage >= 90:
    grade = 'A'                    
elif percentage >= 80:
    grade = 'B'     
elif percentage >= 70:
    grade = 'C'

#Print numbers from 1 to 100.
for i in range(1,101):
    print(i)

#Print only even numbers between 1 and 100.
for i in range(1,101):
    if i % 2 == 0:
        print(i)

#print the multiplication table of a given number.
number= int(input("Enter a number to print its multiplication table: "))
for i in range (1,11):
    print(f"{number} x {i} = {number * i} ")

#calculate the sum of first n natural numbers.
n = int(input("Enter the value of n: "))
sum_of_naturals = sum(range(1, n + 1))
print(f"The sum of first {n} natural numbers is: {sum_of_naturals}")
