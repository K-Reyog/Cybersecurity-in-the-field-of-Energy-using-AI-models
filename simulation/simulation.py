import pandas as pd
import joblib


def run_simulation(grid_model, swat_model, network_model):

    grid_features = joblib.load("models/grid_features.joblib")
    swat_features = joblib.load("models/swat_features.joblib")
    network_features = joblib.load("models/network_features.joblib")

    print("\n=================================")
    print("CYBER SAFETY DIGITAL SHIELD")
    print("=================================")


    # ================= GRID =================
    print("\n--- LAYER 1 : GRID SENSOR INPUT ---")

    tau1 = float(input("tau1: "))
    tau2 = float(input("tau2: "))
    tau3 = float(input("tau3: "))
    tau4 = float(input("tau4: "))

    p1 = float(input("p1: "))
    p2 = float(input("p2: "))
    p3 = float(input("p3: "))
    p4 = float(input("p4: "))

    g1 = float(input("g1: "))
    g2 = float(input("g2: "))
    g3 = float(input("g3: "))
    g4 = float(input("g4: "))

    grid_input = [tau1,tau2,tau3,tau4,p1,p2,p3,p4,g1,g2,g3,g4]
    grid_df = pd.DataFrame([grid_input], columns=grid_features)
    grid_pred = grid_model.predict(grid_df)[0]


    # ================= INDUSTRIAL =================
    print("\n--- LAYER 2 : INDUSTRIAL SENSOR INPUT ---")

    flow = float(input("Flow Rate: "))
    pressure = float(input("Pressure: "))
    tank_level = float(input("Tank Level: "))
    pump = float(input("Pump (0/1): "))
    valve = float(input("Valve (0/1): "))

    swat_input = [0]*len(swat_features)
    swat_input[0] = flow
    swat_input[1] = pressure
    swat_input[2] = tank_level
    swat_input[3] = pump
    swat_input[4] = valve

    swat_df = pd.DataFrame([swat_input], columns=swat_features)
    swat_pred = swat_model.predict(swat_df)[0]


    # ================= NETWORK =================
    print("\n--- LAYER 3 : NETWORK INPUT ---")

    duration = float(input("Duration: "))
    src_bytes = float(input("Src Bytes: "))
    dst_bytes = float(input("Dst Bytes: "))
    count = float(input("Connection Count: "))
    srv_count = float(input("Service Count: "))

    net_input = [0]*len(network_features)
    net_input[0] = duration
    net_input[4] = src_bytes
    net_input[5] = dst_bytes
    net_input[22] = count
    net_input[23] = srv_count

    net_df = pd.DataFrame([net_input], columns=network_features)
    net_pred = network_model.predict(net_df)[0]


    # ================= ATTACK TYPES =================

    grid_attack = "Normal"
    industrial_attack = "Normal"
    network_attack = "Normal"

    # Grid logic
    if grid_pred == "unstable":
        if tau4 > 8:
            grid_attack = "Grid Instability Attack"
        elif abs(p2) > 3:
            grid_attack = "Load Manipulation Attack"
        else:
            grid_attack = "General Grid Anomaly"

    # Industrial logic
    if swat_pred == 1:
        if pressure > 90:
            industrial_attack = "Pressure Manipulation Attack"
        elif flow > 80:
            industrial_attack = "Flow Injection Attack"
        elif pump == 1 and flow == 0:
            industrial_attack = "Pump Failure Attack"
        else:
            industrial_attack = "General ICS Attack"

    # Network (depends on your training)
    if net_pred != 0:
        network_attack = net_pred


    # ================= SEVERITY =================

    severity_score = 0

    # Grid
    if tau4 > 8:
        severity_score += 2
    if abs(p2) > 3:
        severity_score += 1

    # Industrial
    if pressure > 90:
        severity_score += 2
    if flow > 80:
        severity_score += 1

    # Network
    if count > 100:
        severity_score += 2
    if src_bytes > 8000:
        severity_score += 1


    if severity_score <= 2:
        severity = "LOW"
    elif severity_score <= 4:
        severity = "MEDIUM"
    else:
        severity = "HIGH"


    # ================= FINAL OUTPUT =================

    print("\n===============================")
    print("CYBER SAFETY REPORT")
    print("===============================")

    print("\nGrid Layer:")
    print("Attack Type:", grid_attack)

    print("\nIndustrial Layer:")
    print("Attack Type:", industrial_attack)

    print("\nNetwork Layer:")
    print("Attack Type:", network_attack)

    print("\nOverall Severity:", severity)