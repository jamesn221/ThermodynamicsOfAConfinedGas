import matplotlib.pyplot as plt
import numpy as np
import scipy.constants

"""
Class containing the functions used to test the results and physical properties of the system. It includes:

1.  Function to find the velocity of a particle at any moment -- Originally used to test conservation of momentum and kinetic energy manually in a collision
2.  Function for reverse engineering the temperature of the system using the Maxwell-Boltzmann distribution, used to test the effectiveness
    of the diffusion equation with the boundary
3.  Function that produce the distribution of particle velocities in the system used to visualise how the system evolves over time
4.  Function to check for conservation of momentum in the system -- Only useful for non diffusion system where energy is not trasferred into the system
5.  Function to check absolute momentum of system to compare at start and end -- Only to be used for elastic particle collisions as it's not conserved otherwise
6.  Function for finding pressure from ideal gas equation
"""



class TESTING:

    def velocity_finder(self): #Finds the total velocity of an input particle
        total_velocity = 0 #Sets initial total velocity to 0
        for a in range (0, 3): #Runs through velocity in each axis
            total_velocity += (self.velocity[a])**2
        return total_velocity #Returns the total velocity
        
    def average_temp_finder(real_list): #Finds the average temperature of the system
        total_velocity = 0 #Sets total velocity to 0
        average_temp = 0 #Sets average temperature of the system to 0
        length = len(real_list)
        for a in range(0, length): #Runs through each particle in the system
            for b in range(0, 3): #Runs through each axis
                total_velocity += ((real_list[a].velocity[b])**2) #Finds the square of the total velocity
            total_velocity += real_list[a].rot_energy #Sums the additional rotational energy if it were to be kinetic
        average_temp = ((total_velocity * real_list[0].mass) / scipy.constants.Boltzmann) #Calculates the system temperature by reverse engineering the Maxwell-Boltzmann distribution
        average_temp = (average_temp / (length)) #Finds the mean across all particles
        return average_temp #Returns the temperature of the system
    
    def velocity_distribution(real_list): #Function for producing variables needed for velocity distribution
        length = len(real_list)
        counter = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] #Counter for number of particles in each range of velocities
        ranges = [0] #Sets he number of particles with 0 velocity to 0
        total_velocity_save = 0 #Sets minimum for velocity to be larger than to be saved
        for a in range(0, length): #Runs through each particle in system
            total_velocity = 0 #Resets the velocity to 0 for each particle
            for b in range(0, 3): #Runs through each axis
                total_velocity += real_list[a].velocity[b]**2
            total_velocity = np.sqrt(total_velocity) #Finds the particle total velocity
            if total_velocity > total_velocity_save:
                total_velocity_save = total_velocity #Saves the velocity if it's larger than the previously recorded largest velocity
        total_velocity = 0
        for c in range(0, length): #Runs through each particle in system
            total_velocity = 0
            for d in range(0, 3): #Runs through each axis
                total_velocity += real_list[c].velocity[d]**2
            total_velocity = np.sqrt(total_velocity) #Finds particle velocity
            for e in range(0, 20):
                if total_velocity >= ((total_velocity_save*(e))/20) and total_velocity < ((total_velocity_save*(e+1))/20): #Runs through made ranges of particle velocities to assign each particle to a range
                    counter[e+1] = counter[e+1] + 1 #Increases the counter for number of particles in the range by 1
        difference = total_velocity_save/20 #Used to find mid-point of each range to be used to plot
        for f in range(0, 20):
            mid_point = (total_velocity_save*f)/20 + difference
            ranges = np.append(ranges, mid_point) #Saves the mid-point of each range
        total_velocity_save = 1.5 * total_velocity_save #To be used to produce max value of velocity distribution function
        return ranges, counter, total_velocity_save #Returns the mid-points of each range and the number of particles that fall into that range
    
    def velocity_distribution_plotter(ranges, counter, macro_mass, temp, total_velocity_save, num_particles): #Function for producing plot of velocity distribution

        v = np.linspace(0, total_velocity_save, 500)#Sets the range of values used to produce the Maxwell-Boltzmann distribution
        boltzmann = ((macro_mass / (2 * np.pi * scipy.constants.Boltzmann * temp)) ** (3/2) * 4 * np.pi * v**2 * np.exp(-macro_mass * v**2 / (2 * scipy.constants.Boltzmann * temp))) #Calculates values for the Maxwell-Boltzmann distribution

        plt.plot(v, 15*num_particles*boltzmann, label="Maxwell-Boltzmann Distribution") #Plots the Maxwell-Boltzmann distribution
        plt.plot(ranges, counter, label="Simulation Distribution") #Plots the distribution
        plt.title("Distribution of Particle Velocities")
        plt.xlabel(r"Speed (m/s), v")
        plt.ylabel("Frequency")
        plt.show() #Shows the graph
    
    def total_energy_finder(real_list): #Function for finding the total energy of the system to be used as a test at start and end of the simulation
        total_energy = 0
        length = len(real_list)
        for a in range(0, length): #Runs through each particle in the system
            total_velocity = 0
            for b in range(0, 3): #Runs through each axis
                total_velocity += real_list[a].velocity[b]**2
            total_energy += (0.5 * real_list[a].mass * total_velocity) #Finds the kinetic energy of each particle and sums it to a total
            total_energy += real_list[a].rot_energy #Sums the rotational energy of each particle
        return total_energy #Returns the total energy of the system
    
    def magnitude_momentum_checker(real_list): #Function for finding the total absolute momentum of the system to be used as a test at the start and end of the simulation
        total_momentum = 0
        length = len(real_list)
        for a in range(0, length): #Runs through each particle in the system
            ind_momentum = 0
            for b in range(0, 3):
                ind_momentum += ((real_list[a].mass*real_list[a].velocity[b])**2) #Finds the absolute individual momentum of each particle
            ind_momentum = np.sqrt(ind_momentum)
            total_momentum += ind_momentum #Sums the momentum to a total
        return total_momentum #Returns the absolute system momentum
    
    def ideal_gas_pressure_finder(volume, moles, temp): #Function for finding pressure using the ideal gas equation
        pressure = (moles * temp * scipy.constants.R)/volume #Calculates the pressure value
        return pressure #Returns the pressure



                    