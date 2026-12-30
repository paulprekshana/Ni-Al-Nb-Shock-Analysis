### Ni–Al–Nb Shock Loading: Molecular Dynamics Analysis



This project investigates shock-wave propagation and material response in a Ni–Al–Nb alloy using molecular dynamics simulations with LAMMPS.



The current repository contains simulation input files, the initial atomic structure, the EAM/FS interatomic potential, raw simulation outputs, processed datasets, and Python analysis scripts.



Simulation Details



Material: Ni–Al–Nb alloy



Number of atoms: 60,306



Simulation method: Molecular dynamics



Simulation software: LAMMPS



Interatomic potential: EAM/FS



Shock direction: Z



Current simulation conditions



Temperature



Piston velocity



Direction



300 K



1.3 km/s



Z



300 K



2.0 km/s



Z



300 K



2.5 km/s



Z



600 K



1.3 km/s



Z



900 K



1.3 km/s



Z



Repository Structure



Ni-Al-Nb-Shock-Analysis/

├── simulation/

│   ├── inputs/

│   ├── structures/

│   └── potentials/

├── data/

│   ├── raw/

│   └── processed/

├── analysis/

│   └── scripts/

└── README.md



Analysis



The Python scripts currently included support:



Parsing spatially binned LAMMPS output.



Processing pressure, density, temperature and Z-velocity profiles.



Comparing shock profiles from selected simulation conditions.



Processed datasets currently included cover:



300 K, 2.0 km/s, Z direction.



900 K, 1.3 km/s, Z direction.



Software Requirements



LAMMPS



Python 3



NumPy



Matplotlib



Python dependencies will be listed in requirements.txt.



Project Status



This repository is an ongoing computational materials science project. Additional simulation datasets, analysis scripts, and scientific validation are still being developed.



Scientific assumptions and coordinate-reference questions remain under investigation. Results should therefore be treated as work in progress rather than final validated findings.

