import json
from flask import Flask, request, jsonify
from flask_cors import CORS # Import CORS

# --- Initialization ---
app = Flask(__name__)
CORS(app) # Enable CORS for all routes (allows web app to connect)

# --- Simulated ML Model Logic ---
# In a real application, this would be a trained Machine Learning model.
# Here, we use a simple rule-based system for Lean/QA-focused corrective actions.

def run_analysis(data):
    # Extract necessary variables
    line_id = data.get('line_id')
    material_type = data.get('material_type')
    machine_setting = data.get('machine_setting')
    environmental_humidity = data.get('environmental_humidity')
    machine_age_years = data.get('machine_age_years')
    material_vendor = data.get('material_vendor')

    # --- RULE SET 1: CRITICAL INTERACTION FAILURE ---
    # High Speed + High Humidity (Nylon-Mesh/Polyester-Knit are hygroscopic)
    if machine_setting > 850 and environmental_humidity > 70 and material_type in ['Nylon-Mesh', 'Polyester-Knit']:
        return {
            "severity": "Critical",
            "defect_classification": "Combined High-Speed & Humidity Interaction",
            "root_cause_summary": f"High machine speed ({machine_setting} RPM) combined with high humidity ({environmental_humidity}%) is causing material tearing.",
            "recommended_action_plan": {
                "type": "Immediate Stop / Engineering Review",
                "step_1": f"Immediate stoppage of Line {line_id} until humidity control is functional.",
                "step_2": "Implement a machine setting interlock tied to humidity readings.",
                "step_3": "Change material specification to a less hygroscopic type.",
            }
        }

    # --- RULE SET 2: MACHINE AGING FAILURE ---
    # Older machines (5+ years) struggle with high-stress materials
    if machine_age_years >= 5 and material_type in ['Cotton-Denim', 'Polyester-Knit']:
        return {
            "severity": "High",
            "defect_classification": "Component Wear & Preventative Maintenance Failure",
            "root_cause_summary": f"The machine is over {machine_age_years} years old and is showing signs of critical wear when processing high-stress materials.",
            "recommended_action_plan": {
                "type": "Preventive Action (P.A.) / Asset Management",
                "step_1": "Schedule Line downtime for full motor and bearing inspection.",
                "step_2": "Move high-stress materials (Cotton-Denim, Polyester-Knit) to newer production lines.",
                "step_3": f"Order and install replacement key components for Line {line_id}.",
            }
        }

    # --- RULE SET 3: HIGH-SPEED MECHANICAL INSTABILITY ---
    # Excessive speed causing mechanical defects regardless of material
    if machine_setting > 800:
        return {
            "severity": "High",
            "defect_classification": "Mechanical Instability / High-Stress Fatigue",
            "root_cause_summary": f"Excessive speed (RPM > 800) has introduced vibration and mechanical fatigue.",
            "recommended_action_plan": {
                "type": "Preventive Action (P.A.) / Control Plan Update",
                "step_1": "Reduce Machine Setting to below 750 RPM immediately.",
                "step_2": f"Schedule Maintenance (PM) for Line {line_id}: Check all drive belts and tension regulators.",
                "step_3": "Update the Control Plan (CP) for this process to set Max RPM at 780.",
            }
        }

    # --- RULE SET 4: VENDOR RISK ASSESSMENT ---
    # Flag known inconsistent vendors when conditions are slightly off
    if material_vendor == 'Vendor C' or data.get('environmental_temp') < 23.0:
        return {
            "severity": "Medium",
            "defect_classification": "Material Sourcing / Environmental Fluctuation",
            "root_cause_summary": "Low temperature or inconsistent material quality from Vendor C is causing material brittleness or warp.",
            "recommended_action_plan": {
                "type": "Correction (C) / Supplier Management",
                "step_1": "Adjust ambient temperature to 25°C immediately.",
                "step_2": f"Place a temporary hold on all material stock from {material_vendor}.",
                "step_3": f"Conduct an on-site audit of {material_vendor}'s quality processes.",
            }
        }

    # --- RULE SET 5: LOW-SEVERITY DEFAULT (HUMAN FACTOR) ---
    # If no machine or environmental rule triggers, assume operator deviation
    return {
        "severity": "Low",
        "defect_classification": "Human Factor / Training Gap (SOP Deviation)",
        "root_cause_summary": f"Defect occurred under standard conditions, indicating a possible deviation in procedure by Operator {data.get('operator_id')}.",
        "recommended_action_plan": {
            "type": "Corrective Action (C.A.) / Training",
            "step_1": f"Operator {data.get('operator_id')} requires immediate re-training on Standard Operating Procedure (SOP).",
            "step_2": "Initiate an 8D problem-solving process to formalize the root cause investigation.",
            "step_3": "Supervisor to monitor output quality for the next 2 production shifts.",
        }
    }


# --- API Endpoint ---
@app.route('/api/defect_analysis', methods=['POST'])
def defect_analysis():
    # Basic check to ensure JSON data is received
    if not request.json:
        return jsonify({"status": "Error", "message": "Missing JSON data in request"}), 400

    input_data = request.json
    
    # Run the simulated analysis engine
    analysis_result = run_analysis(input_data)
    
    # Return a combined response including the input data and the analysis
    response = {
        "status": "Success",
        "input_data": input_data,
        "analysis": analysis_result
    }
    
    return jsonify(response)


# --- Main Execution ---
if __name__ == '__main__':
    # You MUST install the CORS package: pip install flask-cors
    # NOTE: Using debug=True means the server will auto-reload when you save changes to app.py
    app.run(debug=True, host='0.0.0.0', port=5000)