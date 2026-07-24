print("=== Welcome to BMI (Body Mass Index) calculator ===")
def bmi(weight, height):
    BMI = weight / (height ** 2)
    return BMI

name = input("Enter your name: ")
user_weight = float(input("Enter your weight (kg): "))
user_height = float(input("Enter your height (m): "))

ans = bmi(user_weight, user_height)

if ans < 18.5:
    status = "Underweight"
elif 18.5 <= ans < 24.9: 
    status = "Normal weight" 
elif 25 <= ans < 29.9:
    status = "Over Weight"   
elif ans >= 30:
    status = "Obese"
else:
    status = "Invalid Number"
           
    

print("=== BMI Final Report ===")
print(f"Name : {name} ")
print(f"Your weight: {user_weight}")
print(f"Your height: {user_height}")
print(f"BMI : {ans}")
print(f"Category : {status}")


