import numpy as np
from general import object
import scipy.constants
from timeit import default_timer as timer


"""
Class containing all the functions necessary for the step by step running of the simulation. It includes
1.      Old function for detecting wall collisions
2.      Old function for detecting the axis and wall of the collision
3.      Old function for resolving a particle collision with a boundary
4.      Function for moving particle forward by time step in a temporary store
5.      Function for moving the particle forward by time step
6.      Function for detecting a particle-particle collision
7.      Function for resolving a particle-particle collision
8.      Function to randomly initialise particle velocities
9.      Function to randomise particle x-coordinate
10.     Function to randomise particle y-coordinate
11.     Function to randomise particle z-coordinate
12.     Function that initialises particle positions and makes sure no particle is within the radius of another particle
13.     Function to do the overall set-up of the particles in the system
14.     Function to estimate how long the simulation will take to complete
15.     Function to check the kinetic energy
16.     New function for detecting wall collisions that can work with time varying boundaries (eg. sinusoidal or linear variation)
17.     Function for resolving a boundary-particle collision using specular reflection
18.     Function for resolving a boundary-particle collision using the energy transfer equation used to mimic diffusion of energy
19.     Function for resolving particle-particle collisions for inelastic collisions
"""


class FUNC:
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
                FUNC.random_x_coordinate(self, wall_1, wall_2) 
            if number == 1:
                FUNC.random_y_coordinate(self, wall_1, wall_2)
            if number == 2:
                FUNC.random_z_coordinate(self, wall_1, wall_2)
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
            FUNC.particle_velocity_initialise(list[b], temp)
            FUNC.random_x_coordinate(list[b], wall_1, wall_2)
            FUNC.random_y_coordinate(list[b], wall_1, wall_2)
            FUNC.random_z_coordinate(list[b], wall_1, wall_2)
            for c in range(0, length_2):
                checker = FUNC.particle_position_initialise(list[b], real_list[c], wall_1, wall_2) #Loop to check none of the particles are too close to another particle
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
                FUNC.euler_cromer_temp(real_list[a], prev_time_step)
            for b in range(0, length):
                time_step = FUNC.wall_collision_detection(real_list[b], wall_1, wall_2)
                if time_step < prev_time_step:
                    prev_time_step = time_step #Saves the new shortest time step
                    wall = True #Turns on wall collision for the shortest time step
                    particle = False #Turns off particle collision if a wall collision happens at a shorter time step
                    choice_1 = b
                    axis = FUNC.wall_detection_axis(real_list[b], wall_1, wall_2) #Saves axis of collision
                for c in range(b+1, length):
                    time_step_1 = FUNC.particle_collision_detection(real_list[b], real_list[c])
                    if time_step_1 < prev_time_step:
                        prev_time_step = time_step_1 #Saves the new shortest time step
                        wall = False #Turns off the wall collision if a particle collision happens at a shorter time step
                        particle = True #If the shortest time step comes from particle collision
                        choice_2 = b #Saves particles that collided
                        choice_3 = c
            for d in range(0, length):
                FUNC.euler_cromer(real_list[d], prev_time_step)
            if wall == True: #Wall collision
                FUNC.wall_resolution(real_list[choice_1], axis)
            if particle == True: #Particle collision
                FUNC.particle_resolution(real_list[choice_2], real_list[choice_3])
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

    #Function for detecting a wall collision with a moving wall
    def new_wall_collision_detection(self, wall_1, wall_2, x, y, ang_freq, time):
        delta_pos_1 = [0, 0, 0]
        delta_vel_2 = [0, 0, 0]
        delta_pos_2 = [0, 0, 0]
        a_1 = [0, 0, 0] #Arrays for quadratic function variables
        b_1 = [0, 0, 0]
        c_1 = [0, 0, 0]
        a_2 = [0, 0, 0]
        b_2 = [0, 0, 0]
        c_2 = [0, 0, 0]
        time_step = 0.01
        for q in range(0, 3): #Goes through each axis
            delta_pos_1[q] = self.position[q] - wall_1[q]
            delta_vel_2[q] = self.velocity[q] - (x + ang_freq*y*np.cos(ang_freq*time))
            delta_pos_2[q] = self.position[q] - (wall_2[q] + x*time + y*np.sin(ang_freq*time))
            a_1[q] = (self.velocity[q])**2
            a_2[q] = (delta_vel_2[q])**2
            b_1[q] = 2*(self.velocity[q])*(delta_pos_1[q])
            b_2[q] = 2*(delta_vel_2[q])*(delta_pos_2[q])
            c_1[q] = ((delta_pos_1[q])**2) + (-1 * ((self.radius)**2))
            c_2[q] = ((delta_pos_2[q])**2) + (-1 * ((self.radius)**2))
        axis = 10 #Set stand out number so error can be easily spotted
        wall = 10 #Set stand out number so error can be easily spotted
        for p in range(0, 3): #Goes through each axis
            determinant_1 = (b_1[p]**2) - (4*a_1[p]*c_1[p]) #Finds the determinant for each wall
            determinant_2 = (b_2[p]**2) - (4*a_2[p]*c_2[p]) #Finds the determinant for each wall
            if determinant_1 >= 0 and a_1[p] != 0: #Tests if the solution is real
                time_temp_1 = ((-1 * b_1[p]) + np.sqrt(determinant_1)) / (2*a_1[p])
                time_temp_2 = ((-1 * b_1[p]) - np.sqrt(determinant_1)) / (2*a_1[p])
                if time_temp_1 < time_step and time_temp_1 > 0 and time_temp_1 > 1e-17: #Stops machine error being a problem and checks if time step is smaller than last recorded
                    time_step = time_temp_1 #Saves the new time step
                    axis = p #Saves the axis
                    wall = 1 #Saves the wall
                if time_temp_2 < time_step and time_temp_2 > 0 and time_temp_2 > 1e-17: #Stops machine error being a problem and checks if time step is smaller than last recorded
                    time_step = time_temp_2 #Saves the new time step
                    axis = p #Saves the axis
                    wall = 1 #Saves the wall
            if determinant_2 >= 0 and a_2[p] != 0:
                time_temp_3 = ((-1 * b_2[p]) + np.sqrt(determinant_2)) / (2*a_2[p])
                time_temp_4 = ((-1 * b_2[p]) - np.sqrt(determinant_2)) / (2*a_2[p])
                if time_temp_3 < time_step and time_temp_3 > 0 and time_temp_3 > 1e-17: #Stops machine error being a problem and checks if time step is smaller than last recorded
                    time_step = time_temp_3 #Saves the new time step
                    axis = p #Saves the axis
                    wall = 2 #Saves the wall
                if time_temp_4 < time_step and time_temp_4 > 0 and time_temp_4 > 1e-17: #Stops machine error being a problem and checks if time step is smaller than last recorded
                    time_step = time_temp_4 #Saves the new time step
                    axis = p #Saves the axis
                    wall = 2 #Saves the wall
        return time_step, axis, wall # Only want to save axis and wall in main function if time_step is also lower than prev_time_step
                                    # This negates the need for wall collisions axis detection function

    #Function for resolving wall collisions with time varying boundary conditions
    def new_wall_collision_resolution_specular(self, axis, x, y, ang_freq, time, wall):
        temp_pressure_store = 0 #Resets the temporary store for pressure to 0 each time the function is used
        temp_pressure_store += abs(self.velocity[axis]*self.mass) #Adds the initial momentum of the particle in the axis direction of the collision
        if wall == 1:
            self.velocity[axis] = -1 * self.velocity[axis] #Resolves the stationary wall collisions
        if wall == 2:
            self.velocity[axis] = (-1 * self.velocity[axis]) + (2 * x) + (2 * ang_freq * y * np.cos(ang_freq * time)) #Resolves the moving wall collisions
        temp_pressure_store += abs(self.velocity[axis]*self.mass) #Adds the momentum of the particle in the axis direction of collision after the collision to find the change in momentum
        return temp_pressure_store #Returns the change in momentum equivalent to pressure exerted

    #Function for resolving wall collisions using a modified diffusion equation
    def new_wall_collision_resolution_diffuse(self, axis, x, y, ang_freq, time, wall, wall_temp, thermal_cond):
        temp_pressure_store = 0 #Resets the temporary pressure store to 0 each time the function is used
        temp_pressure_store += abs(self.velocity[axis]*self.mass) #Adds the initial momentum of the particle in the axis direction of the collision
        tot_particle_vel = 0
        temp_grad = 0
        vel_store = 0
        for a in range(0, 3): #Sums velocity over all axis
            tot_particle_vel += (self.velocity[a])**2
        tot_particle_vel += self.rot_energy
        particle_temp = (self.mass * tot_particle_vel) / (scipy.constants.Boltzmann) #Reverse engineers approximate temperature of particle based on its velocity
        delta_vel = np.sqrt((32 * (np.pi**2) * self.radius * thermal_cond * abs(self.velocity[axis]) * scipy.constants.epsilon_0 * abs(wall_temp - particle_temp) * 1.67 * (10**-27) * (10**-16) * (3 * (10**-10)))/(6 * np.sqrt(2*(self.radius**2)) * self.mass * ((1.6 * (10**-19)))**2))
        temp_grad = wall_temp - particle_temp
        if temp_grad >= 0:
            vel_store = abs(self.velocity[axis]) + delta_vel #Updates velocity
        elif temp_grad < 0:
            vel_store = abs(self.velocity[axis]) - delta_vel #Updates velocity
        if wall == 1:
            self.velocity[axis] = vel_store #Resolves the stationary wall collisions
        if wall == 2:
            self.velocity[axis] = (-1 * vel_store) + (2 * x) + (2 * ang_freq * y * np.cos(ang_freq * time)) #Resolves the moving wall collisions
        temp_pressure_store += abs(self.velocity[axis]*self.mass) #Adds the momentum of the particle in the axis direction of collision after the collision to find the change in momentum
        return temp_pressure_store #Returns the change in momentum equivalent to pressure exerted


    #Function for particle collisions involving interanl degrees of freedom
    def new_particle_resolution(self, body):
        kin_energy_1 = 0 #Sets kinetic energies of particles to 0
        kin_energy_2 = 0
        frac_1 = [0, 0, 0] 
        frac_2 = [0, 0, 0]
        for a in range(0, 3):
            vel_temp_2 = (((2*self.mass)/(self.mass + body.mass)) * self.velocity[a]) - (((self.mass - body.mass)/(self.mass + body.mass)) * body.velocity[a]) #Uses conservation of momentum and kinetic energy in each axis
            vel_temp_1 = (((self.mass - body.mass)/(self.mass + body.mass)) * self.velocity[a]) + (((2*body.mass)/(self.mass + body.mass)) * body.velocity[a])
            self.velocity[a] = vel_temp_1 #Assigns the resultant velocities of each particle 
            body.velocity[a] = vel_temp_2

        for b in range (0, 3): #Sums the velocity in each axis
            kin_energy_1 += (self.velocity[b])**2
            kin_energy_2 += (body.velocity[b])**2
        kin_energy_1 = ((kin_energy_1)**(1/2)) * 0.5 * self.mass #Calculates the kinetic energies of the particles
        kin_energy_2 = ((kin_energy_2)**(1/2)) * 0.5 * body.mass

        rand_1 = 2
        rand_2 = 2
        while rand_1 > 0.75: #Value set at 0.75 to stop extremities of energy being transferred to internal degrees of freedom
            rand_1 = abs((np.random.randn() + 1) * (self.DoF / (self.DoF + 3))) #Provides a random fraction of energy below 0.75 to go to internal degrees of freedom (eg. rotational)
        while rand_2 > 0.75:
            rand_2 = abs((np.random.randn() + 1) * (body.DoF / (body.DoF + 3)))
        rot_energy_1 = rand_1 * (kin_energy_1 + self.rot_energy) #Gives each particle the rotational energy decided by the fraction earlier
        rot_energy_2 = rand_2 * (kin_energy_2 + body.rot_energy)

        rot_difference_1 = self.rot_energy - rot_energy_1 #Finds the difference between the particles start rotational energy and end rotational energy
        rot_difference_2 = body.rot_energy - rot_energy_2

        for c in range(0, 3):
            frac_1[c] = ((self.velocity[c]**2) * 0.5 * self.mass) / kin_energy_1 #Finds the fraction of velocity thats in each axis
            frac_2[c] = ((body.velocity[c]**2) * 0.5 * body.mass) / kin_energy_2
        
        kin_energy_1 += rot_difference_1 #Finds the new total kinetic energy of the particle
        kin_energy_2 += rot_difference_2

        for d in range (0, 3):
            self.velocity[d] = ((frac_1[d] * kin_energy_1 * 2) / self.mass) ** (1/2) #Finds the new velocity of the particle in each axis
            body.velocity[d] = ((frac_2[d] * kin_energy_2 * 2) / body.mass) ** (1/2)

        self.rot_energy = rot_energy_1 #Applies the rotational energy to the particle
        body.rot_energy = rot_energy_2




        
