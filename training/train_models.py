import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

print("Training models...")

# =========================
# GRID MODEL
# =========================

grid = pd.read_csv('datasets/grid/Data_for_UCI_named.csv')

X_grid = grid.drop(["stab","stabf"], axis=1)
y_grid = grid["stabf"]

X_train, X_test, y_train, y_test = train_test_split(
    X_grid, y_grid, test_size=0.2, random_state=42
)

grid_model = RandomForestClassifier(n_estimators=100)
grid_model.fit(X_train, y_train)

# Save model
joblib.dump(grid_model, 'models/grid_model.joblib')

# Save feature structure
joblib.dump(X_grid.columns, 'models/grid_features.joblib')

print("Grid model saved")


# =========================
# SWAT MODEL
# =========================

swat = pd.read_csv('datasets/swat/merged.csv', nrows=200000)

swat = swat.drop(columns=["Timestamp"," Timestamp"], errors='ignore')

y_swat = swat["Normal/Attack"].map({"Normal":0,"Attack":1})
X_swat = swat.drop(["Normal/Attack"], axis=1)

X_swat = X_swat.apply(pd.to_numeric, errors='coerce').fillna(0)

X_train, X_test, y_train, y_test = train_test_split(
    X_swat, y_swat, test_size=0.2, random_state=42
)

swat_model = RandomForestClassifier(n_estimators=100)
swat_model.fit(X_train, y_train)

# Save model
joblib.dump(swat_model, 'models/swat_model.joblib')

# Save feature structure
joblib.dump(X_swat.columns, 'models/swat_features.joblib')

print("SWaT model saved")


# =========================
# =========================
# NETWORK MODEL (UPDATED)
# =========================

columns = [
'duration','protocol_type','service','flag','src_bytes','dst_bytes','land',
'wrong_fragment','urgent','hot','num_failed_logins','logged_in',
'num_compromised','root_shell','su_attempted','num_root','num_file_creations',
'num_shells','num_access_files','num_outbound_cmds','is_host_login',
'is_guest_login','count','srv_count','serror_rate','srv_serror_rate',
'rerror_rate','srv_rerror_rate','same_srv_rate','diff_srv_rate',
'srv_diff_host_rate','dst_host_count','dst_host_srv_count',
'dst_host_same_srv_rate','dst_host_diff_srv_rate',
'dst_host_same_src_port_rate','dst_host_srv_diff_host_rate',
'dst_host_serror_rate','dst_host_srv_serror_rate',
'dst_host_rerror_rate','dst_host_srv_rerror_rate','label'
]

network = pd.read_csv('datasets/network/KDDTrain+.txt', names=columns)

# =========================
# MAP ATTACK TYPES
# =========================

def map_attack(x):
    if x == "normal":
        return "Normal"
    elif x in ["neptune", "smurf", "back", "teardrop"]:
        return "DoS Attack"
    elif x in ["guess_passwd", "ftp_write"]:
        return "Brute Force Attack"
    elif x in ["satan", "ipsweep", "nmap"]:
        return "Probe Attack"
    else:
        return "Other Attack"

network["attack_type"] = network["label"].apply(map_attack)

# =========================
# ENCODE FEATURES
# =========================

network = pd.get_dummies(network, columns=["protocol_type","service","flag"])

# Features and labels
y_net = network["attack_type"]
X_net = network.drop(["label","attack_type"], axis=1)

# Ensure numeric
X_net = X_net.apply(pd.to_numeric, errors='coerce')
X_net = X_net.fillna(0)

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(
    X_net, y_net, test_size=0.2, random_state=42
)

# Train model
network_model = RandomForestClassifier(n_estimators=100)
network_model.fit(X_train, y_train)

# Save model
joblib.dump(network_model, 'models/network_model.joblib')

# Save features
joblib.dump(X_net.columns, 'models/network_features.joblib')

print("Network model saved")

print("All models trained and saved.")