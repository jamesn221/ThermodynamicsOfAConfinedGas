import numpy as np
from functions import FUNC
from user_interface import UI
from testing import TESTING



"""
Contains the function to run the overall user interface and the 4 functions to run the simulation under combinations of conditions 
of either diffuse or specular boundary collisions and either elastic or inelastic particle collisions the functions are detailed below:

1.      Function to run the overall user interface adn set up the simulation
2.      Function that runs the code for diffuse boundary collision conditions and elastic particle collisions
3.      Function that runs the code for diffuse boundary collision conditions and inelastic particle collisions
4.      Function that runs the code for specular boundary collision conditions and elastic particle collisions
5.      Function that runs the code for specular boundary collision conditions and inelastic particle collisions
"""



#Overall Function to take find out what conditions are wanted and to take in the values
def user_interface_runner():
    wall_question = input("Do you want time varying container boundaries? If yes, type YES:    if no, type NO:     ") #Asks if they want time varying voundary conditions
    while wall_question !="YES" and wall_question !="NO": #Continues asking until a valid input is given
        print("You must have typed it wrong. Capital letters matter!")
        wall_question = input("Do you want time varying container boundaries? If yes, type YES:    if no, type NO:     ")
    if wall_question == "YES":
        wall_1, wall_2, volume = UI.user_interface_volume() #Gets inputs for wall variables
        x, y, z, wall_2_max = UI.user_interface_varying_volume(wall_2) #Gets inputs for varying condition variables
    else:
        wall_1, wall_2, volume = UI.user_interface_volume() #Gets inputs for wall variables
        x = 0
        y = 0
        z = 0

    max_time = -5 #Set to detect if there's an error
    if x < 0:
        max_time = abs(wall_2_max/x) #Finds the maximum time the simulation can run with time varying conditions before the box is too small
    time_chooser = [1, 0.1, 0.01, 0.001, 0.0001] #List of times for simulation to choose from

    if z != 0:
        ang_freq = (2 * np.pi) / z #Finds angular frequency of oscillation if it's non-zero
    else:
        ang_freq = 0

    reflection_question = input("Do you want specular or diffuse reflections at boundary? If specular, type SPECULAR:    if diffuse, type DIFFUSE:     ") #Takes input for boundary collision conditions
    while reflection_question != "SPECULAR" and reflection_question != "DIFFUSE": #Continues asking question until a valid input is given
        print("You must have typed it wrong. Capital letters matter!")
        reflection_question = input("Do you want specular or diffuse reflections at boundary? If specular, type SPECULAR:    if diffuse, type DIFFUSE:     ")
    if reflection_question == "SPECULAR":
        wall_temp = 0 #Sets variables for wall conditions with no diffuse equation in use
        thermal_cond = 0
    else:
        wall_temp, thermal_cond = UI.user_interface_wall_temp() #Takes inputs for wall conditions for diffuse equation use

    run_question = input("Do you want to run 1 simulation or several to plot collisions against a variable? For 1 simulation, type 1:    for variable plotting, type VARIABLE:     ") #Takes input for what you want simulated
    while run_question != "1" and run_question != "VARIABLE": #Continues asking for input until a valid input is given
        print("You must have typed it wrong. Capital letters matter!")
        run_question = input("Do you want to run 1 simulation or several to plot collisions against temperature? For 1 simulation, type 1:    for temperature plotting, type VARIABLE:     ")
    if run_question == "1":
        time_run, temp = UI.user_interface_general_variables(max_time) #Takes inputs for a single simulation
        temps = 0
    else:
        temps = UI.plot_vs_temp() #Takes inputs to produce a range of temperatures to be simulated
        temp = temps[0] #Sets start temperature to be simulated
        time_run = 1 #Sets time of simulation to 1 second
        for a in range(0, 5): #Checks through list of times to be simualted until a sufficiently small value is reached
            time_run = time_chooser[a]
            if time_run < max_time or max_time == -5: #Makes sure this time isnt too long for the box to get too small
                break

    while True: #Continues asking for input for number of different species of particles wanted
        try:
            num_species_question = abs(int(input("Please enter number of different species of particle wanted: ")))
        except ValueError:
            print("Sorry that isnt an integer number.")
        else:
            break
    collision_question = input("Do you want elastic or inelastic particle collisions? If elastic, type ELASTIC:    if inelastic, type INELASTIC:     ") #Takes input for type of particle collisions wanted
    while collision_question != "ELASTIC" and collision_question != "INELASTIC": #Continues asking until a valid input is given
        print("You must have typed it wrong. Capital letters matter!")
        collision_question = input("Do you want elastic or inelastic particle collisions? If elastic, type ELASTIC:    if inelastic, type INELASTIC:     ")
    species = 0 #Sets number of species to 0 to create a loop later
    real_list = [] #Adds particle to this array
    while species < num_species_question: #Keeps taking inputs for information about each species of particle until the number input earlier is reached
        if collision_question == "ELASTIC":
            num_particles, macro_mass, moles = UI.user_interface_elastic_collisions() #Takes inputs for the number of macro particles and calculates their mass
            DoF = 0
            macro_radius = ((3 * (3.89*(10**-4)) * (volume/num_particles))/(4 * np.pi)) ** (1/3) #Calculates the radius of each macro particle
            real_list = FUNC.particle_setup(num_particles, wall_1, wall_2, temp, macro_mass, real_list, macro_radius, DoF) #Appends each particle to the array with their positions and velocities
        else:
            num_particles_2, macro_mass_2, DoF, moles = UI.user_interface_inelastic_collisions()
            macro_radius_2 = ((3 * (volume/num_particles_2))/(4 * np.pi)) ** (1/3) #Calculates the radius of each macro particle
            real_list = FUNC.particle_setup(num_particles_2, wall_1, wall_2, temp, macro_mass_2, real_list, macro_radius_2, DoF) #Apends each particle to the array with their positions and velocities
        species += 1 #Moves onto next species in loop
        ranges, counter, total_velocity_save = TESTING.velocity_distribution(real_list)
        TESTING.velocity_distribution_plotter(ranges, counter, macro_mass, temp, total_velocity_save, num_particles)
        ideal_pressure = TESTING.ideal_gas_pressure_finder(volume, moles, temp)
    return wall_1, wall_2, x, y, ang_freq, time_run, wall_temp, thermal_cond, reflection_question, run_question, collision_question, real_list, temps, ideal_pressure #Returns all information needed to run the simualtion

#Function for testing one temperature with elastic particle collisions and diffuse wall collisions
def diffuse_1_elastic(real_list, time_run, wall_1, wall_2, x, y, ang_freq, wall_temp, thermal_cond):
    time = 0 #Sets time back to 0 after user interface duration checker
    pressure = 0 #Sets pressure to 0 at the start of the simulation
    wall_count = 0
    length = len(real_list)
    average_temp_start = TESTING.average_temp_finder(real_list)
    total_energy_start = TESTING.total_energy_finder(real_list)
    total_momentum_start = TESTING.magnitude_momentum_checker(real_list)
    while time < time_run: #Runs until time is reached
        temp_pressure_store = 0 #Sets the temporary store to 0 so no false pressure is added
        wall_coll = False #Sets type of collision back to false after each loop
        part_coll = False #Sets type of collision back to false after each loop
        prev_time_step = 0.01 #Sets time step if no collision occurs in this time
        for a in range(0, length):
            time_step, axis_store, wall_store = FUNC.new_wall_collision_detection(real_list[a], wall_1, wall_2, x, y, ang_freq, time) #Detects wall collision time step and with which axis
            if time_step < prev_time_step: #Will save time step if its shorter than previously shortest one
                prev_time_step = time_step
                axis = axis_store
                wall = wall_store
                wall_coll = True #Saves that a wall collision had the shortest time step
                part_coll = False
                choice_1 = a #Saves which particle had the collision
            for b in range(a+1, length): #Checks for particle collisions with all other particles later in list
                time_step_1 = FUNC.particle_collision_detection(real_list[a], real_list[b]) #Finds the time step for particle collision
                if time_step_1 < prev_time_step: #Saves time step if shorter than previous shortest time step
                    prev_time_step = time_step_1
                    wall_coll = False
                    part_coll = True #Saves that it was a particle collision
                    choice_2 = a #Records the aprticles involved in the collision
                    choice_3 = b
        for c in range(0, length):
            FUNC.euler_cromer(real_list[c], prev_time_step) #Updates the particles positions using the shortest time step found
        if wall_coll == True:
            temp_pressure_store = FUNC.new_wall_collision_resolution_diffuse(real_list[choice_1], axis, x, y, ang_freq, time, wall, wall_temp, thermal_cond) #If it was a wall collision it resolves the collision for the particle and returns the change in pressure
            wall_count += 1
        if part_coll == True:
            FUNC.particle_resolution(real_list[choice_2], real_list[choice_3]) #If it was a particle collision it resolves both particles
        time += prev_time_step #Updates the total time
        for d in range (0, length): #Returns any particles that escape the box due to machine accuracy problems back into the box (not actually found to have been used but there just in case)
            for e in range (0, 3):
                if real_list[d].position[e] < (wall_1[e]-(real_list[d].radius*2)):
                    real_list[d].position[e] = wall_1[e] + real_list[d].radius * 1.1
                    temp_pressure_store = FUNC.new_wall_collision_resolution_diffuse(real_list[d], e, x, y, ang_freq, time, 1, wall_temp, thermal_cond)
                if real_list[d].position[e] > (wall_2[e]+(real_list[d].radius*2)):
                    real_list[d].position[e] = wall_2[e] - real_list[d].radius * 1.1
                    temp_pressure_store = FUNC.new_wall_collision_resolution_diffuse(real_list[d], e, x, y, ang_freq, time, 2, wall_temp, thermal_cond)
        pressure += temp_pressure_store #Sums the pressure from a boundary collision
        print("Time is: ",time) #Prints the time for the user to know how far the simulation it is
    surface_area = 6 * (wall_2[0]-wall_1[0])**2
    pressure = (pressure/surface_area)*(1000/(time))
    average_temp_end = TESTING.average_temp_finder(real_list)
    total_energy_end = TESTING.total_energy_finder(real_list)
    total_momentum_end = TESTING.magnitude_momentum_checker(real_list)
    print("Start temperature is: ",average_temp_start)
    print("End temperature is: ",average_temp_end)
    print("Total start energy of system: ",total_energy_start)
    print("Total end energy of system: ",total_energy_end)
    print("Total start absolute momentum of system: ",total_momentum_start)
    print("Total end absolute momentum of system: ",total_momentum_end)
    print("Final Pressure is: ",pressure)
    


#Function for testing one temperature for inelastic particle collisions and diffuse boundary collisions
def diffuse_1_inelastic(real_list, time_run, wall_1, wall_2, x, y, ang_freq, wall_temp, thermal_cond):
    time = 0 #Sets time to 0 after user interface checking duration simulation will take
    pressure = 0 #Sets pressure to 0 at the start of each simulation
    length = len(real_list)
    average_temp_start = TESTING.average_temp_finder(real_list)
    total_energy_start = TESTING.total_energy_finder(real_list)
    total_momentum_start = TESTING.magnitude_momentum_checker(real_list)
    while time < time_run: #Runs until max time is reached
        temp_pressure_store = 0 #Sets the temporary store back to 0 so no false pressure is added
        wall_coll = False #Sets type of collisions back to false for each loop
        part_coll = False
        prev_time_step = 0.01 #Sets time step if no collision occurs within this time frame
        for a in range(0, length):
            time_step, axis_store, wall_store = FUNC.new_wall_collision_detection(real_list[a], wall_1, wall_2, x, y, ang_freq, time) #Detects time and axis of wall collision for each particle
            if time_step < prev_time_step: #Saves time step if its shorter than previous shortest time step
                prev_time_step = time_step
                axis = axis_store
                wall = wall_store
                wall_coll = True #Saves that its a wall collision
                part_coll = False
                choice_1 = a #Saves the particle involvced in collision
            for b in range(a+1, length): #Runs through for particle collisions with all particles later in the list
                time_step_1 = FUNC.particle_collision_detection(real_list[a], real_list[b]) #Detects time for particle collision
                if time_step_1 < prev_time_step: #Saves time step if shorter than previous shortest time step
                    prev_time_step = time_step_1
                    wall_coll = False
                    part_coll = True #Saves that its a particle collision
                    choice_2 = a #Saves the particles involved in the collision
                    choice_3 = b
        for c in range(0, length):
            FUNC.euler_cromer(real_list[c], prev_time_step) #Updates the particles positions using shortest time step found
        if wall_coll == True:
            temp_pressure_store = FUNC.new_wall_collision_resolution_diffuse(real_list[choice_1], axis, x, y, ang_freq, time, wall, wall_temp, thermal_cond) #Resolves the particle involved in wall collision and returns any change in pressure
        if part_coll == True:
            FUNC.new_particle_resolution(real_list[choice_2], real_list[choice_3]) #Resolves the particles involved in collision
        time += prev_time_step #Updates time of simulation
        for d in range (0, length): #Returns any particles that escape box due to machine accuracy (not actually seen to have been used in tests, there just in case)
            for e in range (0, 3):
                if real_list[d].position[e] < (wall_1[e]-(real_list[d].radius*2)):
                    real_list[d].position[e] = wall_1[e] + real_list[d].radius * 1.1
                    temp_pressure_store = FUNC.new_wall_collision_resolution_diffuse(real_list[d], e, x, y, ang_freq, time, 1, wall_temp, thermal_cond)
                if real_list[d].position[e] > (wall_2[e]+(real_list[d].radius*2)):
                    real_list[d].position[e] = wall_2[e] - real_list[d].radius * 1.1
                    temp_pressure_store = FUNC.new_wall_collision_resolution_diffuse(real_list[d], e, x, y, ang_freq, time, 2, wall_temp, thermal_cond)
        pressure += temp_pressure_store #Sums the pressure
        print("Time is: ",time) #Prints the time for user to see how far through simulation it is
    surface_area = 6 * (wall_2[0]-wall_1[0])**2
    pressure = (pressure/surface_area)*(1000/(time))
    average_temp_end = TESTING.average_temp_finder(real_list)
    total_energy_end = TESTING.total_energy_finder(real_list)
    total_momentum_end = TESTING.magnitude_momentum_checker(real_list)
    print("Start temp is: ",average_temp_start)
    print("End temp is: ",average_temp_end)
    print("Total start energy of system: ",total_energy_start)
    print("Total end energy of system: ",total_energy_end)
    print("Total start absolute momentum of system: ",total_momentum_start)
    print("Total end absolute momentum of system: ",total_momentum_end)
    print("Pressure is: ",pressure)


#Function for simulating for one temperature with elastic particle collisions and specular boundary conditions
def specular_1_elastic(real_list, time_run, wall_1, wall_2, x, y, ang_freq):
    time = 0 #Sets time to 0 after user interface checking simulation duration
    pressure = 0 #Sets pressure to 0 at the start of each simulation
    wall_count = 0
    particle_count = 0
    length = len(real_list)
    total_energy_start = TESTING.total_energy_finder(real_list)
    total_momentum_start = TESTING.magnitude_momentum_checker(real_list)
    while time < time_run: #Runs until target time is reached
        temp_pressure_store = 0 #Sets the temporary store back to 0 so no false pressure is added
        wall_coll = False #Sets type of collision back to false for each loop
        part_coll = False
        prev_time_step = 0.01 #Sets time step if no shorter time step is found
        for a in range(0, length):
            time_step, axis_store, wall_store = FUNC.new_wall_collision_detection(real_list[a], wall_1, wall_2, x, y, ang_freq, time) #Detects wall collisions time step for each particle
            if time_step < prev_time_step: #Saves time step if its shorter than previous shortest time step
                prev_time_step = time_step
                axis = axis_store
                wall = wall_store
                wall_coll = True #Saves that its a wall collisions
                part_coll = False
                choice_1 = a #Saves particle involved in collision
            for b in range(a+1, length): #Checks for time step for collision for each particle later in the list
                time_step_1 = FUNC.particle_collision_detection(real_list[a], real_list[b]) #Finds time step for particle collision
                if time_step_1 < prev_time_step: #Saves time step if its shorter than previous shortest time step
                    prev_time_step = time_step_1
                    wall_coll = False
                    part_coll = True #Saves that its a particle collision
                    choice_2 = a #Saves particles involved in collision
                    choice_3 = b
        for c in range(0, length):
            FUNC.euler_cromer(real_list[c], prev_time_step) #Updates particles using shortest time step found
        if wall_coll == True:
            temp_pressure_store = FUNC.new_wall_collision_resolution_specular(real_list[choice_1], axis, x, y, ang_freq, time, wall) #Resolves particle involved in boundary collision using specular reflection and returns any change in momentum
            wall_count += 1
        if part_coll == True:
            FUNC.particle_resolution(real_list[choice_2], real_list[choice_3]) #Resolves particles involved in collision using elastic collisions
            particle_count += 1
        time += prev_time_step #Updates time of simulation
        for d in range (0, length): #Returns any particles that escape box due to machine accuracy (not actually seen to have been used in tests, there just in case)
            for e in range (0, 3):
                if real_list[d].position[e] < (wall_1[e]-(real_list[d].radius)):
                    real_list[d].position[e] = wall_1[e] + real_list[d].radius * 1.1
                    temp_pressure_store = FUNC.new_wall_collision_resolution_specular(real_list[d], e, x, y, ang_freq, time, 1)
                if real_list[d].position[e] > (wall_2[e]+(real_list[d].radius)):
                    real_list[d].position[e] = wall_2[e] - real_list[d].radius * 1.1
                    temp_pressure_store = FUNC.new_wall_collision_resolution_specular(real_list[d], e, x, y, ang_freq, time, 2)
        pressure += temp_pressure_store #Sums the change in pressure from a boundary collision if it occurs
        print("Time is: ",time) #Prints time so user knows how far through simulation it is
    surface_area = 6 * (wall_2[0]-wall_1[0])**2
    pressure = (pressure/surface_area)*(1000/(time))
    total_energy_end = TESTING.total_energy_finder(real_list)
    total_momentum_end = TESTING.magnitude_momentum_checker(real_list)
    print("Total start energy of system: ",total_energy_start)
    print("Total end energy of system: ",total_energy_end)
    print("Total start absolute momentum of system: ",total_momentum_start)
    print("Total end absolute momentum of system: ",total_momentum_end)
    print("Pressure is: ", pressure)


#Function for simulating for one temperature with specular boundary collisions and inelastic particle collisions
def specular_1_inelastic(real_list, time_run, wall_1, wall_2, x, y, ang_freq):
    time = 0 #Sets time back to 0 after user interface chacking duration of simulation
    pressure = 0 #Sets pressure to 0 at the start of simulation
    length = len(real_list)
    total_energy_start = TESTING.total_energy_finder(real_list)
    total_momentum_start = TESTING.magnitude_momentum_checker(real_list)
    while time < time_run: #Runs until time set is reached
        temp_pressure_store = 0 #Sets the temporary store back to 0 so no false pressure is added
        wall_coll = False #Sets type of collision back to false for each loop
        part_coll = False
        prev_time_step = 0.01 #Sets time step if no shorter time step is found
        for a in range(0, length):
            time_step, axis_store, wall_store = FUNC.new_wall_collision_detection(real_list[a], wall_1, wall_2, x, y, ang_freq, time) #Finds time step and axis of collision for each particle
            if time_step < prev_time_step: #Saves time step if it's shorter than previous shortest time step
                prev_time_step = time_step
                axis = axis_store
                wall = wall_store
                wall_coll = True #Saves that it's a wall collision
                part_coll = False
                choice_1 = a #Saves the particle that collided
            for b in range(a+1, length):
                time_step_1 = FUNC.particle_collision_detection(real_list[a], real_list[b]) #Checks for particle collisions with all particles later in the list
                if time_step_1 < prev_time_step: #Saves time step if its shorter than previous shortest time step
                    prev_time_step = time_step_1
                    wall_coll = False
                    part_coll = True #Saves that it's a particle collision
                    choice_2 = a #Saves the particles involved in the collision
                    choice_3 = b
        for c in range(0, length):
            FUNC.euler_cromer(real_list[c], prev_time_step) #Updates the particle positions based on the time step found
        if wall_coll == True:
            temp_pressure_store = FUNC.new_wall_collision_resolution_specular(real_list[choice_1], axis, x, y, ang_freq, time, wall) #Resolves particle wall collision using specular reflection and returns any pressure change
        if part_coll == True:
            FUNC.new_particle_resolution(real_list[choice_2], real_list[choice_3]) #Resolves particle collision using inelastic collision
        time += prev_time_step #Updates time of simulation
        for d in range (0, length): #Returns any particles that escape box due to machine accuracy (not actually seen to have been used in tests, there just in case)
            for e in range (0, 3):
                if real_list[d].position[e] < (wall_1[e]-(real_list[d].radius*2)):
                    real_list[d].position[e] = wall_1[e] + real_list[d].radius * 1.1
                    temp_pressure_store = FUNC.new_wall_collision_resolution_specular(real_list[d], e, x, y, ang_freq, time, 1)
                if real_list[d].position[e] > (wall_2[e]+(real_list[d].radius*2)):
                    real_list[d].position[e] = wall_2[e] - real_list[d].radius * 1.1
                    temp_pressure_store = FUNC.new_wall_collision_resolution_specular(real_list[d], e, x, y, ang_freq, time, 2)
        pressure += temp_pressure_store #Adds any pressure from a boundary collision
        print("Pressure is: ",pressure)
        print("Time is: ",time) #Prints time of simulation so user knows how far through simulation it is
    surface_area = 6 * (wall_2[0]-wall_1[0])**2
    pressure = (pressure/surface_area)*(1000/(time))
    total_energy_end = TESTING.total_energy_finder(real_list)
    total_momentum_end = TESTING.magnitude_momentum_checker(real_list)
    print("Total start energy of system: ",total_energy_start)
    print("Total end energy of system: ",total_energy_end)
    print("Total start absolute momentum of system: ",total_momentum_start)
    print("Total end absolute momentum of system: ",total_momentum_end)
    print("Pressure is: ",pressure)





###########################################################################
#                                                                         #
#   Old code used to run the simulation before more variances were added  #
#                                                                         #
###########################################################################

"""
wall_1 = [0, 0, 0] #Sets boundary conditions
wall_2 = [10, 10, 10]
asking = False

while asking == False: #Loop to check if you want to proceed with simulation
    res = user_interface()
    num_particles, time_run, temp = res #Splits up returns from user_interface

    real_list = particle_setup(num_particles, wall_1, wall_2, temp) #Sets up particle positions and velocities
    length = len(real_list)
    checker = sim_time_test(real_list, length, wall_1, wall_2) #Tests how long simulation will take
    sim_time, time_running = checker
    print("The test time simulated was: ",sim_time)
    print("The time it took was: ", time_running)
    asking = user_interface_checker(sim_time, time_running, time_run) #Asks if you want to proceed with simulation


time = 0 
wall_collisions = 0 #Tracks how many wall collisions there are
particle_collisions = 0 #Tracks how many particle collisions there are
while time < time_run: #Overall loop for time thats simulated
    wall = False
    particle = False
    prev_time_step = 0.001
    for a in range(0, length): #Goes through loop of all particles
        euler_cromer_temp(real_list[a], prev_time_step) #Temporarily moves particles forward to look for wall collisions
    for b in range(0, length):
        time_step = wall_collision_detection(real_list[b], wall_1, wall_2) #Checks for collisions with walls
        if time_step < prev_time_step: #Checks if time step is shorter than previously recorded shortest one
            prev_time_step = time_step #Saves the new shortest time step
            wall = True #Saves as wall collision
            particle = False #Turns off particle collision
            choice_1 = b #Records which particle has the shortest time step for a wall collision
            axis = wall_detection_axis(real_list[b], wall_1, wall_2) #Records which axis the collision happened on
        for c in range(b+1, length): #Searches through for particle collisions
            time_step_1 = particle_collision_detection(real_list[b], real_list[c])
            if time_step_1 < prev_time_step:
                prev_time_step = time_step_1 #Saves the new shortest time step
                wall = False #Turns off wall collision
                particle = True #Records as particle collision
                choice_2 = b
                choice_3 = c
    for d in range(0, length):
        euler_cromer(real_list[d], prev_time_step) #Shifts particles forward by the shortest time step recorded
        object.save_data(real_list[d]) #Saves the positions of the particles
    if wall == True: #Checks if it was a wall collision
        wall_resolution(real_list[choice_1], axis) #Resolves the wall collision
        wall_collisions += 1
    if particle == True: #Checks if it was a particle collision
        particle_resolution(real_list[choice_2], real_list[choice_3]) #Resolves the particle collision
        particle_collisions += 1
    time += prev_time_step #Moves the simulation forward by the time step
"""