# 🎓 Student Batch Classification System using Machine Learning

A machine learning–powered web application that analyzes student academic and skill-based data to **automatically classify students into learning batches**.  
This system helps educators and institutions group students effectively for **personalized guidance, self-learning, or special focus programs**.

---

## 🚀 Project Overview

This project uses **unsupervised learning (K-Means clustering)** to analyze student performance across multiple dimensions such as problem-solving ability, coding proficiency, internships, attendance, and projects.

Based on the analysis, students are categorized into batches like:
- **BATCH-A** – Self Learners / High Performers  
- **BATCH-B** – Students who need a clear roadmap and guidance  
- **BATCH-C** – Students requiring special focus and mentoring  

The system is deployed as a **Flask web application**, where:
- User inputs student details via UI
- The ML model predicts the appropriate batch
- The result is stored in a **CSV file (Excel-compatible)** for further analysis

---

## 🧠 Machine Learning Workflow

1. **Data Collection**
   - Student academic and activity-based features
2. **Data Preprocessing**
   - Feature scaling using `StandardScaler`
3. **Modeling**
   - K-Means clustering
   - Optimal K chosen using the **Elbow Method**
4. **Cluster Interpretation**
   - Clusters mapped to meaningful learning categories
5. **Deployment**
   - Flask-based web UI
   - Results stored in CSV

---

## 📊 Key Features Used

- Problem Solving Score (0–100)
- Coding Subject Average (0–100)
- Number of Courses Completed
- Number of Internships
- Attendance Percentage
- Number of Projects

---

## 📈 Data Analysis & Visualization

### 🔹 Cluster Summary (Mean Values)
This table shows how each cluster differs in terms of performance.

![Cluster Summary](Summary.png)

---

### 🔹 Elbow Method for Optimal K
Used to determine the best number of clusters for K-Means.

![Elbow Method](elbow_method.png)

---

### 🔹 PCA-Based Cluster Visualization

This visualization shows how student data points are grouped into distinct clusters after dimensionality reduction using PCA.  
Each color represents a different learning batch identified by the K-Means algorithm.

![PCA Cluster Visualization](cluster.png)

---

## 🌐 Web Application Interface

The Flask UI allows users to input student details and instantly get the predicted batch.

![Web UI](UI_image.png)

---

## 📁 CSV / Excel Storage Output

All predictions are automatically stored in a CSV file, which can be opened in Excel for reporting and analysis.

![CSV Output](excel_stored.png)

---

## 🛠️ Tech Stack

- **Python**
- **Scikit-learn**
- **Pandas, NumPy**
- **Flask**
- **HTML & CSS**
- **Joblib**
- **CSV File Storage**

---

## ▶️ How to Run the Project

```bash
pip install -r requirements.txt
python app.py

