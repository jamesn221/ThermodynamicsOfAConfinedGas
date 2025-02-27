import numpy as np
from user_interface import user_interface
from user_interface import user_interface_checker
from functions import particle_setup
from functions import sim_time_test
from functions import euler_cromer_temp
from functions import euler_cromer
from functions import wall_collision_detection
from functions import wall_detection_axis
from functions import particle_collision_detection
from functions import wall_resolution
from functions import particle_resolution
from user_interface import user_interface_volume
from user_interface import user_interface_general_variables
from user_interface import user_interface_elastic_collisions
from user_interface import user_interface_inelastic_collisions
from user_interface import user_interface_wall_temp
from user_interface import plot_vs_temp
from user_interface import user_interface_varying_volume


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


#Overall Function to take find out what conditions are wanted and to take in the values
def user_interface_runner():
    wall_question = input("Do you want time varying container boundaries? If yes, type YES:    if no, type NO:     ") #Asks if they want time varying voundary conditions
    while wall_question !="YES" and wall_question !="NO": #Continues asking until a valid input is given
        print("You must have typed it wrong. Capital letters matter!")
        wall_question = input("Do you want time varying container boundaries? If yes, type YES:    if no, type NO:     ")
    if wall_question == "YES":
        wall_1, wall_2, volume = user_interface_volume() #Gets inputs for wall variables
        x, y, z, wall_2_max = user_interface_varying_volume(wall_2) #Gets inputs for varying condition variables
    else:
        wall_1, wall_2, volume = user_interface_volume() #Gets inputs for wall variables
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
        wall_temp, thermal_cond = user_interface_wall_temp() #Takes inputs for wall conditions for diffuse equation use

    run_question = input("Do you want to run 1 simulation or several to plot collisions against a variable? For 1 simulation, type 1:    for variable plotting, type VARIABLE:     ") #Takes input for what you want simulated
    while run_question != "1" and run_question != "VARIABLE": #Continues asking for input until a valid input is given
        print("You must have typed it wrong. Capital letters matter!")
        run_question = input("Do you want to run 1 simulation or several to plot collisions against temperature? For 1 simulation, type 1:    for temperature plotting, type VARIABLE:     ")
    if run_question == "1":
        time_run, temp = user_interface_general_variables(max_time) #Takes inputs for a single simulation
        temps = 0
    else:
        temps = plot_vs_temp() #Takes inputs to produce a range of temperatures to be simulated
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
            num_particles, macro_mass = user_interface_elastic_collisions() #Takes inputs for the number of macro particles and calculates their mass
            DoF = 0
            macro_radius = ((3 * (volume/num_particles))/(4 * np.pi)) ** (1/3) #Calculates the radius of each macro particle
            real_list = particle_setup(num_particles, wall_1, wall_2, temp, macro_mass, real_list, macro_radius, DoF) #Appends each particle to the array with their positions and velocities
        else:
            num_particles_2, macro_mass_2, DoF = user_interface_inelastic_collisions()
            macro_radius_2 = ((3 * (volume/num_particles_2))/(4 * np.pi)) ** (1/3) #Calculates the radius of each macro particle
            real_list = particle_setup(num_particles_2, wall_1, wall_2, temp, macro_mass_2, real_list, macro_radius_2, DoF) #Apeends each particle to the array with their positions and velocities
        species += 1 #Moves onto next species in loop
    return wall_1, wall_2, x, y, ang_freq, time_run, wall_temp, thermal_cond, reflection_question, run_question, collision_question, real_list, temps #Returns all information needed to run the simualtion