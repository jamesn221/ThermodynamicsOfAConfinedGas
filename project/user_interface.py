import math

#Function for taking in number of particles, time you want simulated and temperature of the gas you want simulated
def user_interface():
    while True:
        try:
            num_particles = abs(int(input("Please enter number of macro particles wanted: "))) #Takes input for number of particles
        except ValueError: #Checks input is valid
            print("Sorry that isnt an integer number.")
        else:
            break #Breaks loop for number of particles
    while True:
        try:
            time_run = abs(float(input("Please enter time in seconds you want simulated: "))) #Takes input for time simulated
        except ValueError: #Checks input is valid
            print("Sorry that isnt a number.")
        else:
            break #Breaks loop for time you want simulated
    while True:
        try:
            temp = abs(float(input("Please enter temperature of gas you want simulated: "))) #Takes input for temperature of gas
        except ValueError: #Checks input is valid
            print("Sorry that isnt a number.")
        else:
            break #Breaks loop for temperature
    return num_particles, time_run, temp #Returns values to be used in simulation

#Tells you how long the simulation will take and asks if you want to continue with the full simulation
def user_interface_checker(sim_time, time_running, time_run):
    asking = False
    estimate_sim_mins = math.ceil(((time_run / sim_time) * time_running) / 60) #Estimates the time the simulation will take in minutes
    print("The simulation will run for approximately ", estimate_sim_mins, " minutes")
    question = input("Would you like to proceed with the simulation with these numbers? If yes, type: YES       If no, type: NO        : ") #Asks if they want to run the simulation with the inputted values
    while question != "YES" and question != "NO": 
        question = input("You must have typed it wrong, capital letters matter. ")
    if question == "YES":
        asking = True
    return asking #Returns whether you want to continue with the simulation

#Function for taking input for volume of container
def user_interface_volume():
    while True:
        try:
            volume = float(input("Please enter the volume of container you want simulated: "))
        except ValueError:
            print("Sorry that isnt a number.")
        else:
            if volume > 0:
                break
            else:
                print("You can't have a negative volume")
                True
    len_box = volume ** (1/3) #Treats container as cube and calculates the dimensions
    wall_1 = [0, 0, 0]
    wall_2 = [len_box, len_box, len_box]
    return wall_1, wall_2, volume #Returns the dimensions of the container