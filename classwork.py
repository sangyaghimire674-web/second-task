#to check if a person can ride a roller coaster based on their age and height
age=int(input("Enter your age: "))
height = int(input("Enter your height in cm: "))

if age < 12 and height < 140:
    print("you can ride the roller coaster")
else:
    print("you cannot ride the roller coaster")
    
#design a traffic light
light = input("Enter the traffic light color (green, yellow, red): ")
if light == "green":
    print("go")
elif light == "yellow":
    print("slow down")
elif light == "red":
    print("stop")
else:
    print("invalid traffic light color")
    

# program that takes a number from 1 to 4 and prints the corresponding season
number = int(input("Enter a number from 1 to 4: "))
match number:
    case 1:
        print("spring")
    case 2:
        print("summer")
    case 3:
        print("autumn")
    case 4:
        print("winter")
    case 5:
        print("unknown")


username="admin"
password="pass123"

if username == "admin":
    if password == "pass123":
        print("valid login")
    else:
        print("wrong password")
else:
    print("wrong password")
    
#developing a ticket booking system for a movie theater
age = int(input("Enter age: "))
member = input("Membership (yes/no): ").lower()

if age < 12:
    price = 0
elif age <= 60:
    if member == "yes":
        price = 150
    else:
        price = 200
else:
    price = 100

print("Ticket price:", price)


#to calculate the bonus for an employee based on their salary and years of service  
salary = float(input("Enter salary: "))
years = int(input("Enter years of service: "))

if years > 5:
    bonus = salary * 0.05
else:
    bonus = 0

print("Bonus:", bonus)
 

#to calculate the area of a circle based on the radius provided by the user
radius = float(input("Enter radius: "))
area = 3.14 * radius * radius
print("Area of circle:", area)


#to calculate the total wage for an employee based on their age,gender,and wage per day
age = int(input("Enter age: "))
gender = input("Enter gender (M/F): ").upper()
days = int(input("Enter working days: "))

if age >= 18 and age < 30:
    if gender == "M":
        wage = 700
    else:
        wage = 750
elif age >= 30 and age <= 40:
    if gender == "M":
        wage = 800
    else:
        wage = 850
else:
    print("Invalid age")
    wage = 0

total = wage * days
print("Total wage:", total)

#to check if a number is a multiple of 3, 5, or both
num = int(input("Enter number: "))

if num % 3 == 0 and num % 5 == 0:
    print("Fizz Buzz")
elif num % 3 == 0:
    print("Fizz")
elif num % 5 == 0:
    print("Buzz")
else:
    print(num)
