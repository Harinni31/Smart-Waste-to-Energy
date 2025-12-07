from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
from geopy.distance import geodesic
import numpy as np

app = Flask(__name__)
CORS(app)

# ----------------------------
# Global persistent state
# ----------------------------
state = {
    "plants": [
        {"id": 1, "name": "Biogas Plant", "location": (13.000, 80.180), "type": "biogas", "capacity": 100, "currentLoad": 50, "energyOutput": 5000},
        {"id": 2, "name": "Incineration Plant", "location": (13.090, 80.290), "type": "incineration", "capacity": 120, "currentLoad": 60, "energyOutput": 6000}
    ],
    "trucks": [
        {"id": 1, "name": "Truck-001", "location": (13.050, 80.250), "status": "active", "capacity": 5, "currentLoad": 2, "fuelEfficiency": 4.0, "route": None},
        {"id": 2, "name": "Truck-002", "location": (13.020, 80.280), "status": "active", "capacity": 6, "currentLoad": 3, "fuelEfficiency": 4.5, "route": None}
    ],
    "total_waste_processed": 0,
    "energy_generated": 0,
    "co2_saved": 0,
    "fuel_saved": 0,
    "routes_optimized": 0
}

# ----------------------------
# Home route
# ----------------------------
@app.route('/')
def home():
    return render_template('index.html')


# ----------------------------
# Get current state
# ----------------------------
@app.route('/api/state')
def get_state():
    return jsonify(state)


# ----------------------------
# Add a new plant
# ----------------------------
@app.route('/api/add_plant', methods=['POST'])
def add_plant():
    data = request.json
    data['id'] = max([p['id'] for p in state['plants']], default=0) + 1
    state['plants'].append(data)
    return jsonify({"status": "success", "plant": data})


# ----------------------------
# Remove a plant
# ----------------------------
@app.route('/api/remove_plant', methods=['POST'])
def remove_plant():
    plant_id = request.json['id']
    state['plants'] = [p for p in state['plants'] if p['id'] != plant_id]
    return jsonify({"status": "success"})


# ----------------------------
# Add a new truck
# ----------------------------
@app.route('/api/add_truck', methods=['POST'])
def add_truck():
    data = request.json
    data['id'] = max([t['id'] for t in state['trucks']], default=0) + 1
    state['trucks'].append(data)
    return jsonify({"status": "success", "truck": data})


# ----------------------------
# Remove a truck
# ----------------------------
@app.route('/api/remove_truck', methods=['POST'])
def remove_truck():
    truck_id = request.json['id']
    state['trucks'] = [t for t in state['trucks'] if t['id'] != truck_id]
    return jsonify({"status": "success"})


# ----------------------------
# Update system metrics
# ----------------------------
@app.route('/api/update_metrics', methods=['POST'])
def update_metrics():
    # Random simulation (you can also send real numbers from frontend)
    waste_processed = np.round(np.random.uniform(60, 100), 2)
    energy_generated = int(waste_processed * np.random.uniform(120, 150))
    co2_saved = np.round(waste_processed * np.random.uniform(0.12, 0.25), 2)
    fuel_saved = int(co2_saved * np.random.uniform(10, 20))

    state['total_waste_processed'] += waste_processed
    state['energy_generated'] += energy_generated
    state['co2_saved'] += co2_saved
    state['fuel_saved'] += fuel_saved
    state['routes_optimized'] += len(state['trucks'])

    # Example system efficiency calculation
    bins = [(13.081, 80.274), (13.065, 80.210), (13.010, 80.230)]
    trucks_locations = [t['location'] for t in state['trucks']]
    total_distance = 0
    for b in bins:
        total_distance += min([geodesic(b, t).km for t in trucks_locations])
    system_efficiency = np.round(100 - (total_distance / 10), 2)
    state['system_efficiency'] = system_efficiency

    return jsonify(state)


# ----------------------------
# Run the app
# ----------------------------
if __name__ == '__main__':
    app.run(debug=True)
