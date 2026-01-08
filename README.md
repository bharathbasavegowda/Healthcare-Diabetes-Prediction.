# Healthcare Risk Prediction: Diabetes Engine 

## Executive Summary
This project demonstrates the application of **Predictive Modeling** in a clinical setting. As a Business Analyst, I built a "Risk Engine" to help healthcare providers prioritize patients who show early warning signs of diabetes.

## The Problem
Doctors often have hundreds of test results to review. Manually identifying which patients are at high risk is slow and prone to human error. We need an automated way to flag "At-Risk" individuals based on physiological data.

## The Technical Solution
Using a dataset of 768 patient records, I developed a **Random Forest Classifier**. This model evaluates 5 key clinical markers:
1. **Glucose Levels** (Blood Sugar)
2. **BMI** (Body Mass Index)
3. **Blood Pressure**
4. **Age**
5. **Pregnancy History**

## Strategic Insights
* **Accuracy:** Achieved a baseline accuracy of **61.97%**, serving as a screening tool to assist (not replace) medical professionals.
* **The "Smoking Gun":** My Feature Importance analysis proved that **Glucose** is the #1 predictor of risk, aligning with clinical standards.
* **Risk Management:** Utilized a **Confusion Matrix** to track "False Negatives," ensuring we understand the model's limitations in missing sick patients.

## Tech Stack
* **Language:** Python
* **ML Library:** Scikit-Learn (Random Forest)
* **Visualization:** Matplotlib & Seaborn (Confusion Matrix & Feature Importance)
