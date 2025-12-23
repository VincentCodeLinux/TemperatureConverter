#This loops through the code
while True:
    #This asks the user to input a fahrenheit temperature
    fahrenheit = input("Enter fahrenheit temperature or type 'Exit' to quit: ")
    #If the user types exit then stop the code
    if fahrenheit == "Exit":
        break
    #This converts the fahrenheit number to a float
    fconvert = float(fahrenheit)
    #This does the actual calculation to get the celsius translation
    celsius = (fconvert - 32) * 5/9

    #This prints the celsius answer
    print("fahrenheit is equal to", celsius, "celsius")
