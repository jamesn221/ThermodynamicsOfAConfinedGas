[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/grPkYuzJ)
[![Open in Visual Studio Code](https://classroom.github.com/assets/open-in-vscode-2e0aaae1b6195c2367325f4f02e2d04e9abb55f0b24a779b69b11b9e10269abc.svg)](https://classroom.github.com/online_ide?assignment_repo_id=18284938&assignment_repo_type=AssignmentRepo)


The code requires python 3.11.9 64-bit to run

The files necessary to run the simulation are:

1.      general -- functions to initialise the particles
2.      functions -- all the functions required to resolve the simulation interactions etc.
3.      user_interface -- the functions required to run the user interface
4.      run_project -- functions required to run the overall simulation under different conditions
5.      over_all_runner -- file where the simulation can be started from
6.      testing -- file containing all the testing functions

To start the simulation the file 'over_all_runner' should be run in the terminal and then the user interface instructions followed from the terminal. The testing graph displaying the velocity distribution compared to the Maxwell-Boltzmann distribution can then be closed and the simulation will take place. The time values will appear at each time step covered for a visual update of how far through the simulation the code is. Final and original values for pressure, total energy and absolute momentum of the system are then quoted at the ending of the simulation to be used as comparison and for testing; also the pressure from the ideal gas equation is quoted as a form of comparison. For simulations with diffusion boundary collisions the estimated temperature of the system at the start and end of the simulation is also quoted at the end.