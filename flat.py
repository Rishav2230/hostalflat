flat_rent=int(input("Enter your room rent in hostal in month:"))

food=int(input("Enter your food cost in month:"))

Electricity_bill=int(input("Enter your total electricity bill:"))

per_unit=int(input("Enter your electricity bill unit:"))
total_person=int(input("Enter total number of person in your room:"))
 
total_bill=Electricity_bill*per_unit
output=(food+flat_rent+total_bill)
total_rent=output//total_person

if total_person<1:
   print("YOUR TOTAL RENT IN THIS MONTH",total_rent)
else:
   print(f"PER PERSON RENT is {total_rent}")   
