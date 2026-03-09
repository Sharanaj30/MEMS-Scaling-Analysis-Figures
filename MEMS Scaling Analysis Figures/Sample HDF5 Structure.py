# Read CFD Results Example
import h5py
import numpy as np

with h5py.File('CFD_Results/micro_scale_v1.hdf5', 'r') as f:
    velocity = f['velocity_magnitude'][:]      # m/s
    pressure = f['static_pressure'][:]         # Pa
    turbulence_k = f['turbulent_kinetic_energy'][:]  # J/kg
    mesh_coords = f['geometry_coordinates'][:] # μm coordinates
    
print(f"Velocity range: {velocity.min():.2f} to {velocity.max():.2f} m/s")
print(f"Pressure drop: {pressure.max() - pressure.min():.2f} kPa")
print(f"Mesh elements: {mesh_coords.shape[0]}")