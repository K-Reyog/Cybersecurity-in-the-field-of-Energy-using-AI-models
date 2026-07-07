import joblib
from simulation.simulation import run_simulation

print("Loading AI models...")

grid_model = joblib.load("models/grid_model.joblib")
swat_model = joblib.load("models/swat_model.joblib")
network_model = joblib.load("models/network_model.joblib")

print("Models loaded successfully")

run_simulation(grid_model, swat_model, network_model)