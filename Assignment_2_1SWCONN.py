from sense_emu import SenseHat
import time

#Initialises the Sense HAT Emulator
sense = SenseHat()

#Shows a message on the Sense HAT 
def show_message(text, colour):
    sense.show_message(text, text_colour = colour)
    
#Collecting the temperature data
def getTempData():
    TempReading = [] #Stores the temperature readings in a list
    
    for i in range(10): #Collect 10 readings of the data
        
        temperature = sense.get_temperature()  #Gets the current temp
        print(f"Temperature: {temperature:.2f} Degrees Celsius") #Prints the temp with two decimal places
        
        #Organises into three categories, displays a message and the colour based on the temperature
        if temperature > 22:
            show_message("Too Hot", (255, 0, 0)) #If the temp is more that 22 degrees, the LED shows "too hot"
            #Numbers above represent the RGB colour value. NO.1 = red, NO.2 = green, NO.3 = blue
            #255 = High(red), 0 = Low(green, blue)
            
        elif temperature >= 15 and temperature <= 22: # If temp is more than or equal to 15 but less than or equal to 22 the display shows "Comfortable"
            show_message("Comfortable", (0, 255, 0)) # Colour -> 255 = High(green), 0 = Low(red, blue)
            
        else:
            show_message("Cold", (0, 0, 255)) # Anything below 15, the display will show "Cold" and the colour -> 255 -> High(blue), 0 -> Low(red, green)
            
        TempReading.append(temperature) # Adds the value of the temp to the end of the list
        
        time.sleep(5) # Wait 5 seconds until the next reading
        
    print("Temperature Readings: ", TempReading) # Prints the temperature onto the display
    
# New function to collect and display the humidity data
def getHumidityData():
    HumidityReading = [] # An array to store the readings
    
    for i in range(10): #Collect 10 readings of the data
    
        humidity = sense.get_humidity() # Gets the humidity in a percentage
    
        print(f"Humidity: {humidity:.2f} %") # Prints the humididty with 2 decimal places
    
    #Displays a message and colour based on the humidity percentage
    if humidity > 65: # If the humidity percentage is more than 65, the display will print "Oppressive"
        show_message("Oppressive", (255, 0, 0)) #NO.1 = red, NO.2 = green, NO.3 = blue
            #255 = High(red), 0 = Low(green, blue)
    
    elif humidity >= 55 and humidity <= 65: #If the humidity is more than or equal to 55 but less than or equal to 65, the display shows "sticky"
        show_message("Sticky", (0, 255, 0)) #Colour -> 255 = High(green), 0 = Low(red, blue)

        
    else:
        show_message("Dry", (0, 0, 255)) #Anything else the diplay shows "Dry", colour -> 255 -> High(blue), 0 -> Low(red, green)
        
        HumidityReading.append(humidity) # Adds the value of the humidity to the end of the list
    
        time.sleep(5) # Wait 5 seconds until the next reading
    
    print("Humidity Readings: ", HumidityReading) # Prints the humididty onto the display

    
while True: #Loop will run infinetly until its broken
    user_choice = input("Do you want to collect temperature or humidity data? (temperature/humidity): ") #Allows a user input

    if user_choice == 'temperature': #Checks if the user entered "temperature"
        getTempData() #If so, this function is called
        
    elif user_choice == 'humidity': #Checks if the user entered "humidity"
        getHumidityData() #If so, this function is called
        
    else:
        print("Invalid choice. Please enter 'temperature' or 'humidity'.") #This line gets printed when an invalid input was typed. Loop continues