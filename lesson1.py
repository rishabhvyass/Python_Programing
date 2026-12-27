# name = "Rihabh"
# print("My name is",name)
# age = 22
# print("My age is",age)
# age = 32
# print("After 10 years my age will be",age)
#
# lesson 1
#
# name = "Rishabh"
# age = 22
# future_age = age + 10
#
# print("My name is", name)
# print("My age is", age)
# print("After 10 years my age will be", future_age)

# new concept
#
# name = "Rishabh"
# age = 22
# height = 5.8
#
# print(type(name))
# print(type(age))
# print(type(height))
#
# new chalenge ....
#

# product_name = "laptop"
# price = 50000
# quantity = 3
# discount = 10
#
# discount_per_item = price * (discount / 100)
# discounted_amount = discount_per_item * quantity
# total_price = price * quantity
# final_price = total_price - discounted_amount
#
# print("product:", product_name)
# print("Total price:", total_price)
# print("discounted amount:", discounted_amount)
# print("final price:",final_price)
#
# Why does Python return 15000.0 instead of 15000?
#
# print(10 // 2 )
#
# Your next challenge — Level 3 🔥 :- Build a bill-splitting calculator

restaurant_bill = 2450
gst = 5
tip = 10
people = 4

gst_on_bill = restaurant_bill * (gst / 100)
tip_on_bill = restaurant_bill * (tip / 100)
total_bill = restaurant_bill + gst_on_bill + tip_on_bill
each_person_pay = total_bill / people
print("Restaurant bill:", restaurant_bill)
print("GST amount:", gst_on_bill)
print("Tip amount:", tip_on_bill)
print("Total bill:", total_bill)
print("Each person pays:", each_person_pay)


print(17 // 5) # 3
print(17 % 5) # 2
print(2 ** 4) # 16
print(10 + 5 * 2) # 20
print((10 + 5) * 2) # 30