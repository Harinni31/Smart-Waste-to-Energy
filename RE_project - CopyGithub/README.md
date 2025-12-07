# 🌍 EcoRoute – Smart Waste-to-Energy Routing System

EcoRoute is a simple and effective software system designed to optimize how municipal solid waste is routed to Waste-to-Energy (WTE) or Biogas plants.  
The goal is to reduce landfill usage, improve energy recovery, and lower CO₂ emissions by making waste transportation more efficient.

This project is built using **HTML, CSS, JavaScript** (frontend) and an optional **Flask API** (Python backend).  
For expo purposes, the system currently works using simulated data.

---

## 🚀 Project Overview

Municipal waste is often dumped into landfills even when nearby WTE plants can convert it into biogas or electricity.  
However, poor routing systems and lack of digital tracking cause delays, overflow, and energy loss.

EcoRoute solves this by providing:

- Waste bin monitoring  
- Truck routing visualization  
- WTE plant capacity checking  
- CO₂ reduction estimates  
- A user-friendly dashboard  

---

## 🔧 Tech Stack

### **Frontend**
- HTML  
- CSS  
- JavaScript  
- (Optional) Live Server for UI testing

### **Backend (Optional – if enabled)**
- Python  
- Flask  
- JSON dataset for simulation  

### **Data**
- `sample_data.json` (Simulated waste bin & WTE plant data)

---

## 📁 Folder Structure
RE_PROJECT/
│
├── backend/
│ ├── templates/
│ │ └── index.html
│ │
│ ├── static/
│ │ └── style.css
│ │
│ ├── venv/ (optional virtual environment)
│ ├── app.py
│ ├── requirements.txt
│ └── sample_data.json
│
└── README.md

---

## ▶️ How to Run the Project

### **OPTION 1 – Frontend Only (Simplest)**  
This is the mode used for project expo.

1. Open the project folder in VS Code  
2. Open `backend/templates/index.html`  
3. Right-click → **Open with Live Server**  
   (or open directly in browser)

No backend required.

---

### **OPTION 2 – With Flask Backend (Optional)**

#### Install dependencies:
pip install -r requirements.txt

#### Run Flask server:
python app.py

#### Open browser:
http://127.0.0.1:5000


---

## 🌱 Features

### ✔ Waste Bin Monitoring  
Shows simulated status of bins:  
- Location  
- Current fill level  
- Overflow risk  

### ✔ Smart Routing (Simulated)  
Suggests ideal waste collection path to WTE plants.

### ✔ WTE Plant Capacity Check  
Displays how much load each plant can accept.

### ✔ CO₂ Reduction Indicator  
Estimates how much carbon emissions are saved.

### ✔ Clean Dashboard UI  
Simple and easy to understand for project expo/demo.

---

## 🎯 Impact & Usefulness

- Reduces landfill waste  
- Improves renewable energy generation  
- Saves fuel during waste transport  
- Helps city planners manage waste efficiently  
- Encourages sustainable urban development  

---

## 🧭 Future Enhancements (AI-Enabled)

- Real-time bin sensors (IoT)  
- GPS tracking of trucks  
- AI path optimization  
- Live traffic integration  
- Machine learning-based waste prediction  
- Dashboard analytics for municipalities  

---


# ✔ This project is created for educational & prototype demonstration purposes.
