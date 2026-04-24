# ######### Holiday cost program #########

# This code will calculate and display a users total
# cost for a holiday including plane, hotel, and car rental costs.

# Storage for user inputs:
city_flight = " "
num_nights = " "
rental_days = " "

# Get user's input for which city they will be traviling too
city_flight_options = [
    {"City": " Paris", "Cost": "500"},
    {"City": " Tokyo", "Cost": "600"},
    {"City": "New york", "Cost": "375"},
    {"City": "London", "Cost": "800"}
]

# Printing holiday options
print("Your travel options include:\n ", city_flight_options)

# Asking user for holiday city input
city_flight = input("""Please enter the city you would like to take holiday:
                     """).lower().strip()


# Creating user input for num of nights, typecasing to int for later use
num_nights = input("How many night will you be staying at hotel? ")
num_nights = int(num_nights)


# Creating user input for rental days for car and storing as int()
rental_days = input("please enter the number of days you will rent a car: ")
rental_days = int(rental_days)


# ####### Creating functions for calculations: 4 functions ########

# Hotel_cost() function
def hotel_cost(num1, num2=120):
    """'Hotel_Cost' : this will take the num_nights as
    an agruement and and return a total
    cost for hotel stay (Cost per night: at 120$)"""
    total = num1 * num2
    return total


# Plane_cost() function
def plane_cost(city):
    """ Creating a function that gathers input from city_flight
    taking the price of each city option and displaying the price total"""
    if city == "paris":
        cost = 500
    elif city == "tokyo":
        cost = 600
    elif city == "new york":
        cost = 375
    elif city == "london":
        cost = 800
    else:
        return "City not found"
    return cost


# Car_rental() Function
def car_rental(num1, num2=99):
    """This function will take the rental_days as an agruement
    and return the total cost of care rental
    (Choosen daily rental cost: '99'$)"""
    total_two = num1 * num2
    return total_two


# Holiday_cost() function
def holiday_cost(num_nights, city, rental_days):
    """This function will take three agruements
    num_nights, city_flights, and rental_days
    use the three arguements to call the
    Hotel_cost(), Plane_cost(), and Car_rental()
    Return the total cost for the holiday """
    total = hotel_cost(num_nights) + plane_cost(city) + car_rental(rental_days)
    return total


# Calling final functions and storing as printable variable
final_total = holiday_cost(num_nights, city_flight, rental_days)


# Print all details in an ease to read way
print("Your choose holiday trip is: ", city_flight)
print(f"Your hotel cost will be: {hotel_cost(num_nights)}$")
print(f"Your plane ticket to {city_flight}"
      f"will be: {plane_cost(city_flight)}$")
print(f"Your car rental cost will be: {car_rental(rental_days)}$")
print(f"Your total holiday will cost: {final_total}$")

# Reference for help
# Needed to rerefernce earlier 'If/Else' pdf from github/coursework
# ###################### END OF CODE ############################
