import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.animation import FuncAnimation
from matplotlib.animation import PillowWriter
import scipy.constants

class object:

    def __init__(
    self,
    position = np.array([-1000, -1000, -1000], dtype = float),
    position_temp = np.array([-1000, -1000, -1000], dtype = float),
    velocity = np.array([0, 0, 0], dtype = float),
    deep_x_pos = np.array([], dtype = float),
    deep_y_pos = np.array([], dtype = float),
    deep_z_pos = np.array([], dtype = float),
    radius = 0.05,
    mass = scipy.constants.m_u,
    DoF = 0,
    rot_energy = 0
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

    def euler_cromer_temp(self, deltaT):
        for i in range(0,3):
            self.position[i] += self.velocity[i]*deltaT

    def euler_cromer(self, deltaT):
        for i in range(0,3):
            self.position[i] += self.velocity[i]*deltaT

    def save_data(self):
        self.deep_x_pos = np.append(self.deep_x_pos, self.position[0])
        self.deep_y_pos = np.append(self.deep_y_pos, self.position[1])
        self.deep_z_pos = np.append(self.deep_z_pos, self.position[2])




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
