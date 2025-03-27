import numpy as np
from timeit import default_timer as timer
from run_project import user_interface_runner
from run_project import specular_1_elastic
from run_project import specular_1_inelastic
from run_project import diffuse_1_elastic
from run_project import diffuse_1_inelastic
from user_interface import UI
from functions import FUNC
from testing import TESTING


"""
Set of if statements designed to use the user inputs to run the correct type of simulation:
1.      Under specular boundary collision conditions with elastic particle collisions -- For modelling with ideal gas assumptions
2.      Under specular boundary collision conditions with inelastic particle collisions -- For modelling with internal degrees of freedom active eg. rotational
3.      Under diffuse boundary collision conditions with elastic particle collisions -- For modelling a system thermally connected to another
4.      Under diffuse boundary collision conditions with inelastic particle collisions -- For modelling a system thermally connected to another with internal degrees of freedom
"""


default_question = UI.default_conditions() #Asks whether default parameters are wanted
if default_question == "YES": #Sets the parameters if default ones are wanted
    real_list= []
    wall_1 = [0, 0, 0]
    wall_2 = [1, 1, 1]
    x = 0
    y = 0
    ang_freq = 0
    time_run = 0.0005
    reflection_question = "SPECULAR"
    run_question = "1"
    collision_question = "ELASTIC"
    temp = 300
    num_particles = 2000
    DoF = 0
    macro_radius = 3.59e-3
    macro_mass = 9.99e-25
    moles = 1e-18
    volume = 1
    real_list = FUNC.particle_setup(num_particles, wall_1, wall_2, temp, macro_mass, real_list, macro_radius, DoF) #Initialises the particles with default parameters
    ranges, counter, total_velocity_save = TESTING.velocity_distribution(real_list) #Produces values to make velocity distribution graph
    TESTING.velocity_distribution_plotter(ranges, counter, macro_mass, temp, total_velocity_save, num_particles) #Produces the velocity distribution graph
    ideal_pressure = TESTING.ideal_gas_pressure_finder(volume, moles, temp)
else: #Runs full user interface if custom parameters are wanted
    wall_1, wall_2, x, y, ang_freq, time_run, wall_temp, thermal_cond, reflection_question, run_question, collision_question, real_list, temps, ideal_pressure = user_interface_runner() 


if reflection_question == "SPECULAR" and run_question == "1" and collision_question == "ELASTIC": #1
    specular_1_elastic(real_list, time_run, wall_1, wall_2, x, y, ang_freq) #Runs the function with the conditions given by the user

if reflection_question == "SPECULAR" and run_question == "1" and collision_question == "INELASTIC": #2
    specular_1_inelastic(real_list, time_run, wall_1, wall_2, x, y, ang_freq) #Runs the function with the conditions given by the user

if reflection_question == "DIFFUSE" and run_question == "1" and collision_question == "ELASTIC": #3
    diffuse_1_elastic(real_list, time_run, wall_1, wall_2, x, y, ang_freq, wall_temp, thermal_cond) #Runs the function with the conditions given by the user

if reflection_question == "DIFFUSE" and run_question == "1" and collision_question == "INELASTIC": #4
    diffuse_1_inelastic(real_list, time_run, wall_1, wall_2, x, y, ang_freq, wall_temp, thermal_cond) #Runs the function with the conditions given by the user

print("Pressure from ideal gas equation is: ",ideal_pressure)


