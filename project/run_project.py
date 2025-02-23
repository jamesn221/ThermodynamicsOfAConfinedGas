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