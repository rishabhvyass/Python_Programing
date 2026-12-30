actual_house_price = float(input("Enter the Actual house price: "))
if actual_house_price <= 0:
    print("Invalid house price")
    raise SystemExit
predicted_house_price = float(input("Enter the Predicted house price: "))

# Calculation
error = predicted_house_price - actual_house_price

absolute_error = abs(error)

percentage_error = (absolute_error / actual_house_price) * 100

# prints the given values
print(f"Actual price: {actual_house_price}")
print(f"Predicted price: {predicted_house_price}")
print(f"Error: {error}")
print(f"Absolute error: {absolute_error}")
print(f"Percentage error: {percentage_error}%")


# part 1 = Determine prediction direction
if error > 0:
    position = "Overprediction"
elif error < 0:
    position = "Underprediction"
elif error == 0:
    position = "Perfect Prediction"
else:
    position = "not considerd"
# prints Prediction Direction
print(f"Prediction direction: {position}")

# part 2 = Evaluate prediction quality
if percentage_error == 0:
    position = "Perfect"
elif percentage_error <= 5:
    position = "Excellent"
elif percentage_error <= 10:
    position = "Good"
elif percentage_error <= 20:
    position = "Average"
elif percentage_error >= 20:
    position = "Poor"
else:
    position = "not considerd"
# prints performace
print(f"Performance: {position}")



# print(10 == 10.00) # True
# print(5 <= 5 < 10)# true
# print(10 > 20 or 5 < 8) # true
# print(not (10 > 5)) # false
# print(True and False or True) # true
# print(10 != "10") # true
# print(-5 < -2 < 0) # false
# print(abs(-10) == 10.0) # true