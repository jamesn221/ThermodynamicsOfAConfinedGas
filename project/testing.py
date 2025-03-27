import matplotlib.pyplot as plt
import numpy as np
import scipy.constants
from functions import particle_setup

"""
Class containing the functions used to test the results and physical properties of the system. It includes:

1.  Function to find the velocity of a particle at any moment -- Originally used to test conservation of momentum and kinetic energy manually
2.  Function for reverse engineering the temperature of the system using the Maxwell-Boltzmann distribution, used to test the effectiveness
    of the diffusion equation with the boundary
3.  Function that produce the distribution of particle velocities in the system used to visualise how the system evolves over time
4.  Function to check for conservation of momentum in the system -- Only useful for non diffusion system where energy is not trasferred into the system
"""



class TESTING:

    def velocity_finder(self):
        total_velocity = 0
        for a in range (0, 3):
            total_velocity += (self.velocity[a])**2
        return total_velocity
        
    def average_temp_finder(real_list):
        total_velocity = 0
        average_temp = 0
        length = len(real_list)
        for a in range(0, length):
            for b in range(0, 3):
                total_velocity += ((real_list[a].velocity[b])**2)
        average_temp = ((total_velocity * real_list[0].mass) / scipy.constants.Boltzmann)
        average_temp = (average_temp / (length))
        return average_temp
    
    def maxwell_boltzmann(real_list):
        length = len(real_list)
        counter = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        ranges = []
        total_velocity_save = 0
        for a in range(0, length):
            total_velocity = 0
            for b in range(0, 3):
                total_velocity += real_list[a].velocity[b]**2
            total_velocity = np.sqrt(total_velocity)
            if total_velocity > total_velocity_save:
                total_velocity_save = total_velocity
        total_velocity = 0
        for c in range(0, length):
            total_velocity =0
            for d in range(0, 3):
                total_velocity += real_list[c].velocity[d]**2
            total_velocity = np.sqrt(total_velocity)
            for e in range(0, 20):
                if total_velocity >= ((total_velocity_save*(e))/20) and total_velocity < ((total_velocity_save*(e+1))/20):
                    counter[e] = counter[e] + 1
        difference = total_velocity_save/20
        for f in range(0, 20):
            mid_point = (total_velocity_save*f)/20 + difference
            ranges = np.append(ranges, mid_point)
        return ranges, counter
    
    def ke_finder(real_list):
        total_ke = 0
        length = len(real_list)
        for a in range(0, length):
            total_velocity = 0
            for b in range(0, 3):
                total_velocity += real_list[a].velocity[b]**2
            total_ke += (0.5 * real_list[a].mass * total_velocity)
        return total_ke

                    