
# QUESTION 1: CHECK WHETHER A NUMBER IS PRIME OR NOT

num = int(input("Enter a number: "))

if num <= 1:
    print("Not a prime number")
else:
    for i in range(2, num):
        if num % i == 0:
            print("Not a prime number")
            break
    else:
        print("It is a prime number")


# QUESTION 2: SWAP THE CONTENTS OF A AND B

A = 5
B = 12

temp = A
A = B
B = temp

print("After swapping:")
print("A =", A)
print("B =", B)


# QUESTION 3: CALCULATE BMI

weight = float(input("Enter your weight in kilograms: "))
height = float(input("Enter your height in centimeters: "))

height = height / 100

bmi = weight / (height * height)

print("Your BMI is:", bmi)

if bmi < 18.5:
    print("Underweight")
elif bmi < 25:
    print("Normal")
elif bmi < 30:
    print("Overweight")
else:
    print("Obese")


# QUESTION 4: CALCULATE PROFIT OR LOSS

cp = float(input("Enter cost price: "))
sp = float(input("Enter selling price: "))

if cp <= 0:
    print("Cost price must be greater than zero")

elif sp > cp:
    profit = sp - cp
    percentage = (profit / cp) * 100
    print("Profit is:", profit)
    print("Profit percentage is:", percentage, "%")

elif sp < cp:
    loss = cp - sp
    percentage = (loss / cp) * 100
    print("Loss is:", loss)
    print("Loss percentage is:", percentage, "%")

else:
    print("The shop broke even")
    print("No profit or loss")


# QUESTION 5: CALCULATE AREA AND COST OF TILES

length = float(input("Enter room length in meters: "))
width = float(input("Enter room width in meters: "))
cost = float(input("Enter cost per square meter: "))

area = length * width

total_cost = area * cost

print("Area of the room is:", area, "square meters")
print("Total cost of tiles is:", total_cost)
