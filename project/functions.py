import numpy as np
from general import object
import scipy.constants
from timeit import default_timer as timer


#Function for detecting a collision with a wall
def wall_collision_detection(self, wall_1, wall_2): # Takes in a particle and the boundaries of the wall
    time_step = 10 #Set a time step if no collision occurs by 10 seconds
    for a in range(0, 3): #Runs through each axis
        time_temp_1 = 9.9
        time_temp_2 = 9.9
        if self.position_temp[a] >= wall_2[a]:
            time_temp_1 = abs(((wall_2[a] - self.position[a]))/self.velocity[a]) #Detects when a collision will occur with wall 2
        if self.position_temp[a] <= wall_1[a]:
            time_temp_2 = abs(((self.position[a] - wall_1[a]))/self.velocity[a]) #Detects when a collision will occur with wall 1
        if time_temp_1 <= time_temp_2 and time_temp_1 < time_step: #Saves the time step if its shorter than the previous shortest one
            time_step = time_temp_1
        if time_temp_2 < time_temp_1 and time_temp_2 < time_step: #Saves the time step if its shorter than the previous shortest one
            time_step = time_temp_2
    return time_step #Returns the shortest time step for that particle

#Function for detecting which wall the particle collided with
def wall_detection_axis(self, wall_1, wall_2): # Takes in a particle and the boundaries of the wall
    time_temp_1 = 0.001
    time_temp_2 = 0.001
    time_temp_3 = 0.001
    if self.position_temp[0] >= wall_2 [0] and self.velocity[0] != 0:
        time_temp_1 = abs(((wall_2[0] - self.position[0]))/self.velocity[0])
    if self.position_temp[0] <= wall_1[0] and self.velocity[0] != 0:
        time_temp_1 = ((abs(wall_1[0] - self.position[0]))/self.velocity[0])
    if self.position_temp[1] >= wall_2[1] and self.velocity[1] != 0:
        time_temp_2 = ((abs(wall_2[1] - self.position[1]))/self.velocity[1])
    if self.position_temp[1] <= wall_1[1] and self.velocity[1] != 0:
        time_temp_2 = ((abs(wall_1[1] - self.position[1]))/self.velocity[1])
    if self.position_temp[2] >= wall_2[2] and self.velocity[2] != 0:
        time_temp_3 = ((abs(wall_2[2] - self.position[2]))/self.velocity[2])
    if self.position_temp[2] <= wall_1[2] and self.velocity[2] != 0:
        time_temp_3 = ((abs(wall_1[2] - self.position[2]))/self.velocity[2])
    
    if time_temp_1 < time_temp_2 and time_temp_1 < time_temp_3:  # Change x axis only
        axis = 0
    elif time_temp_2 < time_temp_1 and time_temp_2 < time_temp_3: # Change y axis only
        axis = 1
    elif time_temp_3 < time_temp_1 and time_temp_3 < time_temp_2:  # Change z axis only
        axis = 2
    elif time_temp_1 < time_temp_3 and time_temp_1 == time_temp_2:  # Change x and y axis
        axis = 3
    elif time_temp_1 < time_temp_2 and time_temp_1 == time_temp_3:  # Change x and z axis
        axis = 4
    elif time_temp_2 < time_temp_1 and time_temp_2 == time_temp_3: # Change y and z axis
        axis = 5
    elif time_temp_1 == time_temp_2 and time_temp_1 == time_temp_3: # Change x,y and z axis
        axis = 6
    return axis #Returns the axis the particle collided with

#Function for specular reflection of the partile off the boundary
def wall_resolution(self, axis): #Takes in the particle and the axis the particle collided with
    if axis == 0: #Decided by function wall_detection_axis
        self.velocity[0] = -1 * self.velocity[0] #Reverses the particles velocity in the given axis
    if axis == 1:
        self.velocity[1] = -1 * self.velocity[1]
    if axis == 2:
        self.velocity[2] = -1 * self.velocity[2]
    if axis == 3:
        self.velocity[0] = -1 * self.velocity[0]
        self.velocity[1] = -1 * self.velocity[1]
    if axis == 4:
        self.velocity[0] = -1 * self.velocity[0]
        self.velocity[2] = -1 * self.velocity[2]
    if axis == 5:
        self.velocity[1] = -1 * self.velocity[1]
        self.velocity[2] = -1 * self.velocity[2]
    if axis == 6:
        self.velocity[0] = -1 * self.velocity[0]
        self.velocity[1] = -1 * self.velocity[1]
        self.velocity[2] = -1 * self.velocity[2]

#Function for moving particle in the temporary position store
def euler_cromer_temp(self, deltaT):
    for i in range(0,3): #Through each axis of translation
        self.position_temp[i] = self.position[i] + self.velocity[i]*deltaT

#Function for moving particle in the permenant position store
def euler_cromer(self, deltaT):
    for i in range(0,3): #Through each axis of translation
        self.position[i] += self.velocity[i]*deltaT

#Function for detecting particle collisions
def particle_collision_detection(self, body): #Takes in information of both particles
    delta_V = [0, 0, 0] #Array for storing velocity difference in each axis
    delta_coord = [0, 0, 0] #Array for storing position difference in each axis
    a = 0 #Resets values used in quadratic equation to 0 each time function is called
    b = 0
    c = 0
    time_step = 0.01
    for x in range(0, 3): #Finds delta_V, delta_coord
        delta_V[x] = self.velocity[x] - body.velocity[x]
        delta_coord[x] = self.position[x] - body.position[x]
    for y in range(0, 3): #Sets values to be used in quadratic equation
        a += (delta_V[y])**2
        b += 2 * (delta_V[y] * delta_coord[y])
        c += (delta_coord[y])**2  
    c += -1 * ((self.radius + body.radius)**2)
    determinant = (b**2) + (-4*a*c) #Finds the determinant in the quadratic equation
    if determinant >= 0 and a != 0: #Only checks for real solutions to quadratic
        time_temp_1 = ((-1 * b) + np.sqrt(determinant)) / (2*a) #Finds first real solution
        time_temp_2 = ((-1 * b) - np.sqrt(determinant)) / (2*a) #Finds second real solution
        if time_temp_1 < time_step and time_temp_1 > 0 and time_temp_1 > 5e-17: #Line to negate problems with machine accuracy and store shortest time step
            time_step = time_temp_1
        if time_temp_2 < time_step and time_temp_2 > 0 and time_temp_2 > 5e-17: #Line to negate problems with machine accuracy and store shortest time step
            time_step = time_temp_2
    return time_step #Returns the shortest time step between collisions for the pair of particles inputted

#Function for determining new velocity of particles after collision
def particle_resolution(self, body):
    for a in range(0, 3):
        vel_temp_2 = (((2*self.mass)/(self.mass + body.mass)) * self.velocity[a]) - (((self.mass - body.mass)/(self.mass + body.mass)) * body.velocity[a]) #Uses conservation of momentum and kinetic energy to find new velocity
        vel_temp_1 = (((self.mass - body.mass)/(self.mass + body.mass)) * self.velocity[a]) + (((2*body.mass)/(self.mass + body.mass)) * body.velocity[a]) #Uses conservation of momentum and kinetic energy to find new velocity
        self.velocity[a] = vel_temp_1 #Gives the particles their new velocities
        body.velocity[a] = vel_temp_2

#Function for randomising velocity of particles based on temperature
def particle_velocity_initialise(self, temp):
    np.random.seed()
    velocity_tot = abs(np.random.randn() * np.sqrt((scipy.constants.Boltzmann * temp) / self.mass)) #Finds the velocity
    phi = np.random.uniform((-1 * np.pi) / 2, (np.pi) / 2) #Randomises the direction of the particle
    theta = np.random.uniform(0, 2*np.pi) #Randomises teh direction of the particle
    self.velocity[2] = np.sin(phi) * velocity_tot #Assigns velocity in the z-axis
    velocity_axis = np.sqrt((velocity_tot ** 2) - (self.velocity[2] ** 2))
    self.velocity[0] = velocity_axis * np.cos(theta) #Assigns the veloity in the x-axis
    self.velocity[1] = velocity_axis * np.sin(theta) #Assigns the velocity in the y-axis

#Randomises the x co-ordinates of the particle in the container
def random_x_coordinate(self, wall_1, wall_2):
    self.position[0] = np.random.uniform(wall_1[0] + self.radius, wall_2[0] - self.radius)
    self.position_temp[0] = self.position[0]

#Randomises the y co-ordinates of the particle in the container
def random_y_coordinate(self, wall_1, wall_2):
    self.position[1] = np.random.uniform(wall_1[1] + self.radius, wall_2[1] - self.radius)
    self.position_temp[1] = self.position[1]

#Randomises the z co-ordinates of the particle in the container
def random_z_coordinate(self, wall_1, wall_2):
    self.position[2] = np.random.uniform(wall_1[2] + self.radius, wall_2[2] - self.radius)
    self.position_temp[2] = self.position[2]

#Function for checking the start position of the particle isn't within the radii of another particle
def particle_position_initialise(self, body, wall_1, wall_2):
    distance = 0
    checker = True
    for i in range(0, 2):
        distance += ((self.position[i] - body.position[i])**2) #Sums for the distance between the particles
    distance = np.sqrt(distance) #Square root to find the actual distance
    if distance <= self.radius + body.radius: #Checks if distance between the particles is too small
        number = np.random.randint(0, 2) #Set to randomise one co-ordinate if the particles are too close
        if number == 0:
            random_x_coordinate(self, wall_1, wall_2) 
        if number == 1:
            random_y_coordinate(self, wall_1, wall_2)
        if number == 2:
            random_z_coordinate(self, wall_1, wall_2)
        checker = False
    return checker #Returns a result to restart the loop of checking if a particle was too close to another

#Function for doing all of the particle set up
def particle_setup(num_particles, wall_1, wall_2, temp, macroparticle_mass, real_list, macro_radius, DoF):

    list = [] #Creates a list to store all of the particles

    for a in range(0, num_particles): #Runs through all particles to assign their mass, radius and degrees of freedom
        particle = object(mass = macroparticle_mass,
                          radius = macro_radius,
                          DoF = DoF)
        list = np.append(list, particle) #Appends the particle to a temporary list

    length = len(list)

    for b in range(0, length): #Runs through the list to assign each particle a co-ordinate in the container and a velocity
        length_2 = len(real_list)
        particle_velocity_initialise(list[b], temp)
        random_x_coordinate(list[b], wall_1, wall_2)
        random_y_coordinate(list[b], wall_1, wall_2)
        random_z_coordinate(list[b], wall_1, wall_2)
        for c in range(0, length_2):
            checker = particle_position_initialise(list[b], real_list[c], wall_1, wall_2) #Loop to check none of the particles are too close to another particle
            if checker == False:
                c = 0
            else:
                c += 1
        real_list = np.append(real_list, list[b]) #Appends the particles to a list that will be called upon later
    return real_list #Returns the list to an overall runner for the code

#Function for estimating the time a whole simulation will take
def sim_time_test(real_list, length, wall_1, wall_2): #Takes in info for sim to run a few loops
    count = 0
    test = 0
    time = 0
    start = timer() #Starts timing practice sim
    while count < 4: #Runs for 4 loops
        wall = False
        particle = False
        prev_time_step = 0.001
        if count == 1:
            start = timer() #Starts timing practice sim
            time = 0
        for a in range(0, length): #Moves all particles forward by time step to look for wall collisions
            euler_cromer_temp(real_list[a], prev_time_step)
        for b in range(0, length):
            time_step = wall_collision_detection(real_list[b], wall_1, wall_2)
            if time_step < prev_time_step:
                prev_time_step = time_step #Saves the new shortest time step
                wall = True #Turns on wall collision for the shortest time step
                particle = False #Turns off particle collision if a wall collision happens at a shorter time step
                choice_1 = b
                axis = wall_detection_axis(real_list[b], wall_1, wall_2) #Saves axis of collision
            for c in range(b+1, length):
                time_step_1 = particle_collision_detection(real_list[b], real_list[c])
                if time_step_1 < prev_time_step:
                    prev_time_step = time_step_1 #Saves the new shortest time step
                    wall = False #Turns off the wall collision if a particle collision happens at a shorter time step
                    particle = True #If the shortest time step comes from particle collision
                    choice_2 = b #Saves particles that collided
                    choice_3 = c
        for d in range(0, length):
            euler_cromer(real_list[d], prev_time_step)
        if wall == True: #Wall collision
            wall_resolution(real_list[choice_1], axis)
        if particle == True: #Particle collision
            particle_resolution(real_list[choice_2], real_list[choice_3])
        time += prev_time_step #Steps forward the shortest time step found
        count += 1 #Inreases the counter
    end = timer()
    test = end - start #Calculates time difference from start to end of sim
    return time, test #Returns the time simulated and how long it took to simulate that time

#Function for checking kinetic energy
def kinetic_energy_checker(real_list, length):
    kinetic_energy = 0
    for a in range(0, length): #Goes through full list of particles
        sum_total_velocity = 0
        for b in range(0, 2):
            sum_total_velocity += (real_list[a].velocity[b])**2 #Sums velocity
        kinetic_energy += (np.sqrt(sum_total_velocity)) * real_list[a].mass * 0.5 #Converts to kientic energy
    return kinetic_energy #Returns the total kinetic energy of system