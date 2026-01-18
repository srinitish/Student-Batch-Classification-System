from flask import Flask, render_template, request
import numpy as np
import joblib
import csv
import os

app = Flask(__name__)

model = joblib.load('model.pkl')
scaler = joblib.load('scaler.pkl')

CSV_FILE = "student_predictions.csv"

CLUSTER_MAP = {
    0: "BATCH-C",
    1: "BATCH-A",
    2: "BATCH-B"
}

@app.route('/', methods=['GET', 'POST'])
def index():
    prediction = None

    if request.method == "POST":
        name = request.form['name']
        department = request.form['department']

        features = [
            float(request.form["problem_solving_score"]),
            float(request.form["coding_subject_average"]),
            float(request.form["num_courses_completed"]),
            float(request.form["num_internships"]),
            float(request.form["attendance_percentage"]),
            float(request.form["num_projects"])
        ]

        scaled = scaler.transform([features])
        cluster_id = model.predict(scaled)[0]
        prediction = CLUSTER_MAP[cluster_id]

        # Prepare row for CSV
        row = [
            name,
            department,
            features[0],
            features[1],
            features[2],
            features[3],
            features[4],
            features[5],
            prediction
        ]

        # Write to CSV (append mode)
        file_exists = os.path.isfile(CSV_FILE)

        with open(CSV_FILE, mode='a', newline='') as file:
            writer = csv.writer(file)

            # Write header only once
            if not file_exists:
                writer.writerow([
                    "Name",
                    "Department",
                    "Problem Solving Score",
                    "Coding Subject Average",
                    "Courses Completed",
                    "Internships",
                    "Attendance Percentage",
                    "Projects",
                    "Batch"
                ])

            writer.writerow(row)

    return render_template('index.html', prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)
