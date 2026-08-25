# Calculation for 1st Value Entered
distanceInKilometers = float(input("Enter distance in kilometers: ")) # Asks for the distabce in kilometers to be converted
conversionFactor = 0.621371 # A factor to convert kilometers to miles 
distanceInMiles = distanceInKilometers * conversionFactor # The variable that is the equivalent of the given kilometers in miles
print(f"Distance in Miles: {distanceInMiles}") # Prints the output in a form of a formatted string

# Calculation for the 2nd Value Entered If the User Wants the Program To Be Ran Again
repeatQuestion = input("Do you want to convert another value: (Yes / No)").lower() # Asks if the user wants to repeat the program
if repeatQuestion == "yes": # Checks the response of the user if it is yes or no
    secondDistanceInKilometers = float(input("Enter distance in kilometers: ")) # Line 10 to 12 is the same as the first iteration of the program 
    secondDistanceInMiles = secondDistanceInKilometers * conversionFactor
    print(f"Distance in Miles: {distanceInMiles}")
else:
    print("Program Ended.") # Is the output if the program ended or the user inputted no in the if statement