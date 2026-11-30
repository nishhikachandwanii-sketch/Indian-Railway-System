# Defining Variables for Indian Railway Syatem

# train_name = "Rajdhani Express"
# train_number = 12301
# ticket_price = 2450.50
# is_ac_available = True
# seat_numbers = [1, 2, 3, 4, 5]

# Showing the details using print Function

# print("Train Name: ",train_name)
# print("Train Number: ",train_number)
# print("Ticket Price: ",ticket_price)
# print("AC Availability: ",is_ac_available)
# print("Seat Numbers: ",seat_numbers)

# Show the data types of the variables  using type function

# print("The data type of train_name: ",type(train_name))
# print("The data type of train_number: ",type(train_number))
# print("The data type of ticket_price: ",type(ticket_price))
# print("The data type of is_ac_available: ",type(is_ac_available))
# print("The data type of seat_numbers: ",type(seat_numbers))

# Getting Passenger information
# print("=== Indian Railway Booking System ===")
# passenger_name = input("Enter passenger name: ")
# age = int(input("Enter age: "))
# destination = input("Enter destination: ")

# Display booking confirmation
# print("\n=== Booking Details ===")
# print(f"Passenger: {passenger_name}")
# print(f"Age: {age}")
# print(f"Destination: {destination}")
# print("Booking Confirmed!")

# Arithmetic Operators

# base_price = 1500
# service_charge = 100
# total_price = base_price + service_charge

# print(f"Base Price: ₹{base_price}")
# print(f"Service Charge: ₹{service_charge}")
# print(f"Total Price: ₹{total_price}")

#Comparison operators
# passenger_age = 25
# senior_citizen_age = 60
# is_senior = passenger_age >= senior_citizen_age

# print(f"\n Is passenger senior citizen? {is_senior}")

#Logical operators

# has_ticket = True
# has_id_proof = True
# can_board = has_ticket and has_id_proof

# print(f"Can Board Train? {can_board}")

# Control Flow - If Statements

#Age Based Pricings

# age = int(input("Enter passenger age: "))

# if age < 5:
#     price = 0
#     category = "Infant (Free)"
# elif age < 12:
#     price = 750
#     category = "Child (50% discount)"
# elif age >= 60:
#     price = 1200
#     category = "Senior Citizen (20% discount)"
# else:
#     price = 1500           
#     category = "Adult"

# print(f"Category: {category}")
# print(f"Ticket Price: ₹{price}")    

# For Loop - Display available trains

# trains = [
#     {"name": "Rajdhani Express",
#      "number":12301,
#      "destination":"New Delhi"},
#      {"name": "Shatabi Express",
#      "number":12001,
#      "destination":"Chennai"},
#     {"name": "Duronto Express",
#      "number":12291,
#      "destination":"Mumbai"},      
# ]

# print("Available Trains: ")
# for train in trains:
#     print(f"{train['number']} - {train['name']} to {train['destination']}")

# while Loop - Booking System Menu

