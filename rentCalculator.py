#Inputs we need from the user
# Total rent
# Total food order for snacking
# Electricity unit speeds
# Charge per unit
# persons living in flat

# Output
# Total amount you have to pay


rent =int(input("Enter your hostel rent= "))
food=int(input("Enter the amount of food you ordered= "))
electricity_spend=int(input("Enter total of electricity you spend= "))
charge_per_unit=int(input("Enter the charge per unit= "))
person=int(input("Enter number of persons living in a flat = "))


total_bill=electricity_spend * charge_per_unit

output= (rent+food+total_bill)/ person
print("Each person will pay = ", output)