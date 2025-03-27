import numpy as np
from timeit import default_timer as timer
from run_project import user_interface_runner
from run_project import specular_1_elastic
from run_project import specular_1_inelastic
from run_project import diffuse_1_elastic
from run_project import diffuse_1_inelastic


"""
Set of if statements designed to use the user inputs to run the correct type of simulation:
1.      Under specular boundary collision conditions with elastic particle collisions -- For modelling with ideal gas assumptions
2.      Under specular boundary collision conditions with inelastic particle collisions -- For modelling with internal degrees of freedom active eg. rotational
3.      Under diffuse boundary collision conditions with elastic particle collisions -- For modelling a system thermally connected to another
4.      Under diffuse boundary collision conditions with inelastic particle collisions -- For modelling a system thermally connected to another with internal degrees of freedom
"""

wall_1, wall_2, x, y, ang_freq, time_run, wall_temp, thermal_cond, reflection_question, run_question, collision_question, real_list, temps = user_interface_runner()


if reflection_question == "SPECULAR" and run_question == "1" and collision_question == "ELASTIC": #1
    specular_1_elastic(real_list, time_run, wall_1, wall_2, x, y, ang_freq) #Runs the function with the conditions given by the user

if reflection_question == "SPECULAR" and run_question == "1" and collision_question == "INELASTIC": #2
    specular_1_inelastic(real_list, time_run, wall_1, wall_2, x, y, ang_freq) #Runs the function with the conditions given by the user

if reflection_question == "DIFFUSE" and run_question == "1" and collision_question == "ELASTIC": #3
    diffuse_1_elastic(real_list, time_run, wall_1, wall_2, x, y, ang_freq, wall_temp, thermal_cond) #Runs the function with the conditions given by the user

if reflection_question == "DIFFUSE" and run_question == "1" and collision_question == "INELASTIC": #4
    diffuse_1_inelastic(real_list, time_run, wall_1, wall_2, x, y, ang_freq, wall_temp, thermal_cond) #Runs the function with the conditions given by the user




