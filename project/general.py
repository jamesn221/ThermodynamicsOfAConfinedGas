import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.animation import FuncAnimation
from matplotlib.animation import PillowWriter
import scipy.constants

"""
Class containing the initialisation function for the particles to be used before appending them to a list as well as
functions for storing old positions of the particles listed as below:

1.      Initialisation function for particles
2.      Function for storing positions of particles -- Originally used to assess particle movements visually by plotting

"""

class object:
    # __init__ function to give particles their initial positions, velocities, radius and mass that can be called upon in later functions
    def __init__(
    self,
    position = np.array([-1000, -1000, -1000], dtype = float), #Chosen to be outside of the container so can be easily spotted if errors occur
    position_temp = np.array([-1000, -1000, -1000], dtype = float),
    velocity = np.array([0, 0, 0], dtype = float),
    deep_x_pos = np.array([], dtype = float),
    deep_y_pos = np.array([], dtype = float),
    deep_z_pos = np.array([], dtype = float),
    radius = 0.05, # Radius set for a rough size of a macro particle
    mass = scipy.constants.m_u, #Set to mass of Hydrogen nucleus as default
    DoF = 0, #Set to have no internal degrees of freedom other than translational
    rot_energy = 0 #Set to have no rotational energy at start
    ):
        self.position = np.array(position, dtype = float)
        self.position_temp = np.array(position_temp, dtype = float)
        self.velocity = np.array(velocity, dtype = float)
        self.deep_x_pos = np.array(deep_x_pos, dtype = float)
        self.deep_y_pos = np.array(deep_y_pos, dtype = float)
        self.deep_z_pos = np.array(deep_z_pos, dtype = float)
        self.radius = radius
        self.mass = mass
        self.DoF = DoF
        self.rot_energy = rot_energy


    #Function for saving positions of particle over time so the particle can be tracked 
    def save_data(self):
        self.deep_x_pos = np.append(self.deep_x_pos, self.position[0])
        self.deep_y_pos = np.append(self.deep_y_pos, self.position[1])
        self.deep_z_pos = np.append(self.deep_z_pos, self.position[2])



############################################################################################
#                                                                                          #
#  Contains old live plotting function used to qualitatively asses the simulation running  #
#                                                                                          #
############################################################################################

"""

fig, ax = plt.subplots()
t = particle_1.deep_x_pos
z = particle_1.deep_y_pos

scat = ax.scatter(t[0], z[0], c="b", s=5, label="particle")
ax.set(xlim=[0, 10], ylim=[0, 10], xlabel="x", ylabel="y")
ax.legend()


def update(frames):
    x = t[:frames]
    y = z[:frames]
    data = np.stack([x, y]).T
    scat.set_offsets(data)
    return (scat)

ani = animation.FuncAnimation(fig=fig, func=update, frames=500, interval=200)
plt.show()

"""
