#chapter 2: variables

#boolean = true or false statement variables
#string = storing text/labels
#float = decimals
#int = whole number=
#operators = +, -, *, /

#celsius = fahrenheit -32/1.8
print("we will be converting fahrenheit into celsius!")
print()
#float statemnet = decimal or whole number
fahrenheit = float(input("what is the degrees in fahrenheit?: ")) #: " is for user input
print() #seperate lines in code

#math conversion portion
celsius = (fahrenheit - 32) / 1.8

#output answer
print("it would be", celsius, "in celsius!")
print()

# score = 5 % 3   ; score is 2
# score = 5 % 2   ; score is 1
# score = 5 % 1   ; score is 0

#score = 2 ** 2   ; score is 4
#score  = 2 **3  ; score is 8

#BMI - modulo(%)
#math of bmi = mass/height^2

print("we will be calculating your Body Mass Index (BMI)")
print()
#user input 
mass = float(input("please put in your weight: "))
height = float(input("please put in your height in centimeters: "))
print()
#math portion; BMI conversion

bmi = mass / height ** 2
print("your bmi is", bmi)

#pythagorean theorem.py
print("we will be helping you with any pythagorean theorem questions!")
print()
a = int(input("please enter the length of the short side, a: "))
print()
b = int(input("please enter the second length of the short side, b: "))
print()
c = int(input("Please enter the length of the hypotenuse, c: "))
print()
#math portion

c = (a**2 + b**2)