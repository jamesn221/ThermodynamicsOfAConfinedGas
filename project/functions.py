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