import requests
import csv
import json

# The endpoint of your Flask API
API_URL = "http://127.0.0.1:5000/api/defect_analysis"
CSV_FILE = "test_data.csv"

def run_batch_test():
    """Reads data from CSV, sends to API, and prints analysis results."""
    
    print(f"--- Starting Batch Test: Reading data from {CSV_FILE} ---")
    
    try:
        with open(CSV_FILE, mode='r', newline='') as file:
            # Use DictReader to read each row as a dictionary with column headers as keys
            reader = csv.DictReader(file)
            
            for i, row in enumerate(reader):
                test_number = i + 1
                
                # Convert relevant fields from string to numeric types
                try:
                    data = {
                        "line_id": row['line_id'],
                        "material_type": row['material_type'],
                        "operator_id": row['operator_id'],
                        "material_vendor": row['material_vendor'],
                        
                        # Convert numeric fields
                        "machine_setting": int(row['machine_setting']),
                        "environmental_temp": float(row['environmental_temp']),
                        "environmental_humidity": int(row['environmental_humidity']),
                        "machine_age_years": int(row['machine_age_years']),
                    }
                except ValueError as e:
                    print(f"\n[ERROR] Skipping Test {test_number} due to data type conversion error: {e}")
                    print(f"Row Data: {row}")
                    continue

                print(f"\n--- Running Test {test_number}: Line {data['line_id']} / {data['material_type']} ---")
                
                try:
                    # Send POST request to the API
                    response = requests.post(API_URL, json=data)
                    
                    print(f"Status Code: {response.status_code}")
                    
                    if response.status_code == 200:
                        # Pretty print the JSON response
                        print("Response:")
                        response_json = response.json()
                        print(json.dumps(response_json, indent=4))
                    else:
                        print(f"Error Response: {response.text}")
                        
                except requests.exceptions.ConnectionError:
                    print("\n[CRITICAL ERROR] Connection refused. Is the Flask API server (app.py) running?")
                    return

    except FileNotFoundError:
        print(f"\n[CRITICAL ERROR] Could not find the file '{CSV_FILE}'. Make sure it is in the same folder.")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")

if __name__ == '__main__':
    run_batch_test()