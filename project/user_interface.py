import math
import scipy.constants
import numpy as np

"""
Class containing the functions used to create the user interface, including:
1.      Function that just takes inputs for basic variables for a simple run
2.      Function that asks if the user wants to proceed with the simulation under the conditions they input
3.      Function that takes in the volume of the box and returns its dimensions
4.      Function that takes in variables to produce time varying boundary conditions and the type of time varying boundary conditions (sinusoidal or linear)
5.      Function that takes in the basic variable -- time of simulation, temperature
6.      Function that takes inputs for number of macro-particle, moles and molecular mass and resturns the actual mass of the macro-particles
7.      Function that does the same as 6 but will ask for the degrees of freedom of each species of particle as well
8.      Function that takes inputs for thermal conductivity and temperature of the boundary
9.      Function that takes inputs for variables to run simulation for a variety of temperatures
10.     Function that takes inputs for variables used to plot data
11.     Function that asks if you want default parameters
"""



class UI:

    #Function for taking in number of particles, time you want simulated and temperature of the gas you want simulated
    def user_interface():#1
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
    def user_interface_checker(sim_time, time_running, time_run):#2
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
    def user_interface_volume():#3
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

    #Function for taking inputs for varying boundary conditions
    def user_interface_varying_volume(wall_2):#4
        wall_2_max = wall_2[0] - (wall_2[0] / 5) #Limits the amount the container can shrink to
        x = 0
        y = 0
        z = 0
        periodic_question = input("Do you want the container walls to vary linearly with time or periodically? For linearly, type LIN:    for periodic, type PER:    ") #Asks what time of varying boundary conditions you want
        while periodic_question != "LIN" and periodic_question != "PER": #Repeats question until an acceptable input is given
            print("You must have typed it wrong. Capital letters matter!")
            periodic_question = input("Do you want volume to vary linearly with time or periodically? For linearly, type LIN:    for periodic, type PER:    ")
        if periodic_question == "LIN": #Takes inputs for linearly varying boundary conditions
            print("The equation for variance of the boundaries will be the following equation: ")
            print(wall_2[0], " + x * time") #Gives the structure for the equation by which the conditions will vary
            while True: #Continues to take inputs until a valid input is given
                try:
                    x = float(input("Please enter your wanted value for coefficient 'x':    "))
                except ValueError:
                    print("Sorry that isnt a number.")
                else:
                    break
        else: #Takes inputs for periodic boundary conditions
            while True: #Continues asking for inputs until a valid input is given
                try:
                    y = float(input("Please enter the amplitude of variance in boundary conditions: ")) #Takes in amplitude of oscillation
                except ValueError:
                    print("Sorry that isnt a valid number.")
                else:
                    if y > wall_2_max: #Makes sure the amplitude isnt too large
                        print("This amplitude will make the box too small to fit the particles in. Choose a smaller amplitude.")
                        True
                    else:
                        break
            while True:
                try:
                    z = float(input("Please enter the period of the variation of the boundary conditions in seconds: ")) #Takes in period of oscillation
                except ValueError:
                    print("Sorry that isnt a number.")
                else:
                    if z > 0: #Makes sure the period of oscillation is positive
                        break
                    else:
                        print("You can't have a negative period of oscillation")
                        True
        return x, y, z, wall_2_max #Returns the information needed for varying boundary conditions


    #Functions for taking inputs to run a basic simulation
    def user_interface_general_variables(max_time):#5
        while True: #Continues asking for time simulated until a valid input is given
            try:
                time_run = float(input("Please enter time in seconds you want simulated: "))
            except ValueError:
                print("Sorry that isnt a valid time.")
            else:
                if time_run < max_time and time_run > 0: #Makes sure simulation isnt too long and time given is greater than 0
                    break
                elif max_time == -5: #Added in main running function to run a default time if no input is given
                    break
                else:
                    print("The time is too long for the chosen boundary conditions")
                    True
        while True: #Continues taking inputs for temperature of gas until a valid temperature is given
            try:
                temp = float(input("Please enter temperature of gas you want simulated: "))
            except ValueError:
                print("Sorry that isnt a number.")
            else:
                if temp > 0: #Makes sure the temperature isn positive
                    break
                else:
                    print("You can't have a negative temperature")
                    True
        return time_run, temp #Returns the time of simulation and temperature


    #Function for taking inputs needed for elastic particle collision conditions
    def user_interface_elastic_collisions():#6
        while True: #Continues taking inputs for number of macro particles wanted
            try:
                num_particles = int(input("Please enter number of macro particles wanted: "))
            except ValueError:
                print("Sorry that isnt an integer number.")
            else:
                if num_particles > 0: #Makes sure the value given is positive
                    break
                else:
                    print("You can't have a negative number of macro particles")
                    True
        while True: #Continues taking inputs for number of moles wanted until a valid one is given
            try:
                moles = float(input("Please enter the number of moles you want simulated: "))
            except ValueError:
                print("Sorry that isnt a number.")
            else:
                if moles > 0: #Makes sure the number of moles is positive
                    break
                else:
                    print("You can't have a negative number of moles")
                    True
        while True: #Continues taking inputs for the molecular mass of the particle until a valid input is given
            try:
                mass = float(input("Please enter the molecular mass of particle you want simulated: "))
            except ValueError:
                print("Sorry that isnt a number.")
            else:
                if mass > 0: #Makes sure the mass given is positive
                    break
                else:
                    print("You can't have a negative molecular mass")
                    True
        macro_mass = ((moles*scipy.constants.N_A)/num_particles) * mass * scipy.constants.m_u #Calculates the mass of one macro particle
        return num_particles, macro_mass, moles #Returns the number and mass of the macro particles


    #Function for taking in inputs for conditions needed for inelastic collisions
    def user_interface_inelastic_collisions():#7
        while True: #Continues taking inputs for number of macro particles until a valid input is given
            try:
                num_particles = int(input("Please enter number of macro particles wanted: "))
            except ValueError:
                print("Sorry that isnt an integer number.")
            else:
                if num_particles > 0: #Makes sure the value given is positive
                    break
                else:
                    print("You can't have a negative number of macro particles")
                    True
        while True: #Continues taking inputs for number of moles until a valid input is given
            try:
                moles = float(input("Please enter the number of moles you want simulated: "))
            except ValueError:
                print("Sorry that isnt a number.")
            else:
                if moles > 0: #Makes sure the value given is positive
                    break
                else:
                    print("You can't have a negative number of moles")
                    True
        while True: #Continues taking inputs for molecular mass of the particle until a valid input is given
            try:
                mass = float(input("Please enter the molecular mass of particle you want simulated: "))
            except ValueError:
                print("Sorry that isnt a number.")
            else:
                if mass > 0: #Makes sure the value given is positive
                    break
                else:
                    print("You can't have a negative molecular mass")
                    True
        while True: #Continues taking in inputs for the number of rotational degrees of freedom the particles have until a valid value is given
            try:
                DoF = int(input("Please enter the number of total rotational degrees of freedom the particle has: "))
            except ValueError:
                print("Sorry that isnt an integer number")
            else:
                if DoF > 0 and DoF <= 3: #Makes sure the value given is positive
                    break
                else:
                    print("You can't have a negative value or a value greater than 3 for rotational degrees of freedom")
                    True
        macro_mass = ((moles*scipy.constants.N_A)/num_particles) * mass * scipy.constants.m_u #Calculates the mass of each macro particle
        return num_particles, macro_mass, DoF, moles #Returns the number of macro particles, their mass and their number of rotational degrees of freedom


    #Funtion for taking inputs for the boundary needed for a diffusion equation
    def user_interface_wall_temp():#8
        while True: #Continues taking inputs for the temperature of the wall until a valid input is given
            try:
                wall_temp = float(input("Please enter the temperature of the wall you want simulated: "))
            except ValueError:
                print("Sorry that isnt a number.")
            else:
                if wall_temp > 0: #Makes sure the wall temperature is positive
                    break
                else:
                    print("You can't have a negative wall temperature")
                    True
        while True: #Continues taking inputs for the thermal conductivity of the wall until a valid input is given
            try:
                thermal_cond = float(input("Please enter the thermal conductivity of the wall: "))
            except ValueError:
                print("Sorry that isn't a number.")
            else:
                if thermal_cond > 0 and thermal_cond <= 1: #Makes sure the thermal conductivity given is between 0 and 1
                    break
                else:
                    print("You can't have a negative value or a value greaer than 1.")
                    True
        return wall_temp, thermal_cond #Returns the wall temperature and its thermal conductivity

    #Function for taking in a maximum and minimum temperature to look at how pressure varies in this range of temperatures
    def plot_vs_temp():#9
        while True: #Continues taking an input of minimum temperature until a valid input is given
            try:
                min_temp = float(input("Please enter the lower boundary of temperture you want plotted: "))
            except ValueError:
                print("Sorry that isnt a number.")
            else:
                if min_temp > 0: #Checks the temperature value given is positive
                    break
                else:
                    print("You can't have a negative value of temperature")
                    True
        while True: #Continues taking inputs for maximum temperature until a valid input is given
            try:
                max_temp = float(input("Please enter the upper boundary of temperature you want plotted: "))
            except ValueError:
                print("Sorry that isnt a number.")
            else:
                if max_temp > min_temp: #Checks the maximum temperature is larger than the minimum temperature given
                    break
                else:
                    print("You can't have a value for maximum temperature less than the minimum")
                    True
        while True: #Continues asking for how many different temperatures you want simulated
            try:
                data_points = int(input("Please enter the number of data points you want: ")) 
            except ValueError:
                print("Sorry that isnt an integer number.")
            else:
                if data_points >= 2: #Makes sure the value given is at least 2 (maximum and minimum temperature)
                    break
                else:
                    print("The minimum value is 2")
                    True
        temps = [] #Creates array to store list of temperatures
        temp_difference = (max_temp - min_temp) / (data_points - 1) #Finds the difference in temperature between each point
        for a in range(0, data_points):
            x = min_temp + (temp_difference * a) #Finds the temperature that gets appended to the array
            temps = np.append(temps, x)
        return temps #Returns the array of temperatures

    def user_interface_data_plotter():#10
        selector = False #Sets variable to false for loop to run
        data_points = 0
        while selector == False: #Keeps asking for variable until a valid one is given
            print("Type 1 for Temperature") #Sets out intended answers
            print("Type 2 for Particles")
            print("Type 3 for Volume")
            choice = input("Please enter variable you want tested: ")
            if choice == "1" or choice == "2" or choice == "3": 
                selector = True
        while True: #Keeps asking for number of data points until a valid one is given
            try:
                data_points = abs(int(input("Please enter number of data points wanted: "))) #Takes input for number of data points
            except ValueError:
                print("Sorry that isnt an integer number.")
            else:
                break
        return choice, data_points #Returns the answers to the questions


    def default_conditions():
        print("Would you like to run the default simulation with parameters: ") #Lays out the default parameters for running
        print("")
        print("Specular Wall Collisions")
        print("Elastic Particle Collisions")
        print("Stationary Boundary")
        print(r"Volume = 1m^3")
        print(r"moles = 1e-18 of Hydrogen Gas")
        print("Temperature = 300K")
        print("Number of Macro-Particles = 2000")
        print("Simulation Time = 0.0005 seconds")
        print("This will take approximately 15 minutes")

        default_question = input("Type YES for default or NO for custom:   ")
        while default_question != "YES" and default_question != "NO": #Continues asking the question until a valid answer is given
            print("You must have typed it wrong, capital letters matter.")
            default_question = input("Type YES for default or NO for custom:   ")
        return default_question #Returns the answer to the question