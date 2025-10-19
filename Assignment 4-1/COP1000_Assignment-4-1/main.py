"""
This program calculates prices for custom house signs.
"""

# Declare and initialize variables here.
# Charge for this sign.
# Number of characters.
# Color of characters.
# Type of wood.

charge = 35.00
numChars = int(input("\nPlease enter the number of characters: \n"))
while(numChars <= 0):
    numChars = int(input("\nPlease enter a number that is greater than 0: \n"))
woodType = str(input("\nPlease enter what wood type you would like, either pine wood or oak wood. Please note oak wood is an additional $20 and pine wood is free: \n"))
while(woodType.lower() != "oak" and woodType.lower() != "pine"):
    woodType = str(input("\nPlease enter what wood type you would like, either pine wood or oak wood.: \n"))
color = str(input("\nPlease enter the color you would like: \n"))

# Write assignment and if statements here as appropriate.
if(numChars - 5 > 0):
    additionalChargeForChars = (numChars-5)*4
    charge += additionalChargeForChars
if(woodType.lower() == "oak"):
    charge += 20
if(color.lower() != "black" and color.lower() != "white"):
    charge += 15

# Output Charge for this sign.
print(f"\nThe charge for this sign is ${str(charge)}")
