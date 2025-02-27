import numpy as np
from timeit import default_timer as timer
from run_project import user_interface_runner
from run_project import specular_1_elastic
from run_project import specular_1_inelastic
from run_project import diffuse_1_elastic
from run_project import diffuse_1_inelastic

wall_1, wall_2, x, y, ang_freq, time_run, wall_temp, thermal_cond, reflection_question, run_question, collision_question, real_list, temps = user_interface_runner()

if reflection_question == "SPECULAR" and run_question == "1" and collision_question == "ELASTIC":
    specular_1_elastic(real_list, time_run, wall_1, wall_2, x, y, ang_freq)

if reflection_question == "SPECULAR" and run_question == "1" and collision_question == "INELASTIC":
    specular_1_inelastic(real_list, time_run, wall_1, wall_2, x, y, ang_freq)

if reflection_question == "DIFFUSE" and run_question == "1" and collision_question == "ELASTIC":
    diffuse_1_elastic(real_list, time_run, wall_1, wall_2, x, y, ang_freq, wall_temp, thermal_cond)

if reflection_question == "DIFFUSE" and run_question == "1" and collision_question == "INELASTIC":
    diffuse_1_inelastic(real_list, time_run, wall_1, wall_2, x, y, ang_freq, wall_temp, thermal_cond)

length = len(real_list)

for a in range(0, length):
    print(real_list[a].position)
