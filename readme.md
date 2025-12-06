# ❤️ Heart Disease Prediction using Machine Learning

A machine-learning powered web application that predicts the likelihood of heart disease based on clinical features.  
This project covers data preprocessing, EDA, model training, evaluation, saving the model, and deploying it using Streamlit.

---

## 📸 Application Preview

### **App GUI**
![App GUI](images/app_gui.png)

### **Correlation Heatmap**
![Heatmap](images/heatmap.png)

### **Boxplot Visualization**
![Boxplot](images/boxplot.png)

---

## 📌 Project Description

Heart disease is one of the most significant health issues globally.  
This project predicts whether a person is at **high risk (1)** or **healthy (0)** based on 13 medical parameters:

- Age  
- Sex  
- Chest Pain Type  
- Resting Blood Pressure  
- Cholesterol  
- Fasting Blood Sugar  
- Resting ECG  
- Maximum Heart Rate  
- Exercise Induced Angina  
- Oldpeak  
- ST Slope  
- Number of Major Vessels  
- Thalassemia Type  

The model returns:

- ❌ **High risk — Consult a doctor**  
- ✔️ **Low risk — No heart disease detected**

---

## 🧠 Features

- Clean dataset  
- Exploratory Data Analysis (EDA) with visualizations  
- High-accuracy ML model  
- Saved using Pickle  
- UI built using Streamlit  
- Fast predictions  
- Beginner-friendly structure  

---

## 🏗️ Tech Stack

- Python  
- Pandas  
- NumPy  
- Scikit-Learn  
- Matplotlib / Seaborn  
- Streamlit  
- Pickle  

---

## 📁 Folder Structure

```
heart-disease-prediction/
│── images/
│ ├── app_gui.png
│ ├── heatmap.png
│ └── boxmap.png
│── model.pkl
│── app.py
│── notebook.ipynb
│── requirements.txt
│── README.md
```

### 1️⃣ Clone the Repository
```
bash

git clone https://github.com/ANANT-RAI1101/heart-disease-prediction.git
cd heart-disease-prediction