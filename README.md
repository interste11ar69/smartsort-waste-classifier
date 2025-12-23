# ♻️ SmartSort: AI-Powered Waste Classification
**Deep Learning Solution for Sustainable Waste Management (UN SDG 12)**

[![Hugging Face Space](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-Spaces-yellow)](YOUR_HUGGING_FACE_SPACE_LINK_HERE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![TensorFlow 2.x](https://img.shields.io/badge/TensorFlow-2.x-orange)](https://tensorflow.org)

## 📝 Overview
Incorrect waste sorting is a primary cause of recycling contamination. **SmartSort** is an AI-powered tool developed to automate urban waste classification using Computer Vision. Following the **CRISP-DM methodology**, we trained a Convolutional Neural Network (CNN) to identify waste categories with high precision, helping users contribute to **UN Sustainable Development Goal 12: Responsible Consumption and Production.**

## 🚀 Live Demo
Experience the model in action here: https://huggingface.co/spaces/ntrst11r/smartsort-waste-classifier

## ✨ Key Features
- **4-Class Classification:** Categorizes waste into Organic, Recyclable, Non-Recyclable (Trash), and Hazardous.
- **High Efficiency:** Optimized using **TFLite Quantization**, reducing the model size from 66.9MB to just **7.0MB** for rapid web inference.
- **Robustness:** Trained on an "in-the-wild" dataset of 15,000+ images to handle real-world visual noise and clutter.
- **User-Friendly Interface:** A responsive web application built with Flask for easy image uploads and real-time results.

## 🛠️ Tech Stack
- **AI/ML Framework:** TensorFlow / Keras
- **Architecture:** EfficientNetB1 (Transfer Learning)
- **Data Engine:** Python (NumPy, Pandas, OpenCV)
- **Backend:** Flask
- **Model Deployment:** TensorFlow Lite (TFLite)
- **Hosting:** Hugging Face Spaces

## 📊 Performance & Results
The model achieved a **final validation accuracy of 91.31%** and a **Macro F1-Score of 0.915**.

| Category | Recall | Description |
| :--- | :--- | :--- |
| **Organic** | 95% | Food scraps, peels, biological waste |
| **Hazardous** | 92% | Batteries, chemicals, medical waste |
| **Non-Recyclable** | 90% | Plastic wrappers, styrofoam, soiled containers |
| **Recyclable** | 89% | Paper, glass, plastic bottles, metal cans |

> **Note:** The model is highly calibrated, ensuring that high confidence scores directly correlate with high prediction accuracy.

## 🔬 Methodology (CRISP-DM)
1. **Business Understanding:** Aligning technical goals with UN SDG 12.
2. **Data Understanding:** Aggregating 15,000+ images from diverse sources (Kaggle, Open Repositories).
3. **Data Preparation:** Unified labeling, image resizing (240x240), and GPU-based data augmentation.
4. **Modeling:** Two-phase training (Head Training + Fine-Tuning) using **EfficientNetB1**.
5. **Evaluation:** Detailed analysis using Confusion Matrices and Reliability Diagrams.
6. **Deployment:** Conversion to TFLite and Flask-based web hosting.

## 📸 Screenshots
<img width="1346" height="631" alt="image" src="https://github.com/user-attachments/assets/2b759774-fc5d-4cef-9958-4c4175347143" />


## 🛠️ Installation & Local Setup
1. Clone the repository:
   ```bash
   git clone https://github.com/interste11ar69/smartsort-waste-classifier.git
Install dependencies:
code
Bash
pip install -r requirements.txt
Run the Flask app:
code
Bash
python app.py
👥 The Team
Developed by students from the University of Southeastern Philippines (USeP):
John Benedict P. Supnet
Jaylord Jan A. Boladola
Marc Alvienth T. Hernandez
This project was completed as part of the CS3110 (Modeling and Simulation) course at USeP.
