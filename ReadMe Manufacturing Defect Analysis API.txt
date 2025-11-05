🏭 Manufacturing Defect Analysis API and Dashboard

This repository contains a simple, rule-based defect analysis API (Flask) and a single-page web dashboard (HTML/JavaScript) designed to simulate real-time quality control checks in a manufacturing environment.

The system analyzes input parameters (RPM, Humidity, Machine Age, Material Type) and determines the appropriate Severity, Root Cause, and Corrective Action based on a predefined set of business logic rules.

Project Structure

app.py: The core Python Flask API. It handles incoming JSON data, applies the analysis logic (rules), and returns the results.

index.html: The single-page web dashboard. It contains all HTML, Tailwind CSS, and JavaScript required to gather user input and communicate with the running API.

.gitignore: Standard file to ignore temporary Python files and virtual environments.

requirements.txt: Lists all Python dependencies required to run the API.

🚀 How to Run the Application

Prerequisites

You need Python 3 installed on your system.

1. Install Dependencies

Open your terminal in the project directory and install the necessary Python packages (flask and flask-cors):

pip install -r requirements.txt


2. Start the Flask API Server

The API must be running for the web dashboard to function. In your terminal, run:

py app.py


The server should start and display: * Running on http://127.0.0.1:5000/

3. Launch the Web Dashboard

Once the server is running:

Navigate to the project folder (manufacturing_api).

Double-click the index.html file to open the dashboard in your web browser.

The dashboard will now be connected to your running API. Enter parameters and click "Run Defect Analysis" to see the results of your logic in real-time!