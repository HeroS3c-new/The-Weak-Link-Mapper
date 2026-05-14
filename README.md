# 🏋️‍♂️ The Weak-Link Mapper

**The Weak-Link Mapper** is a specialized biomechanical analysis tool for strength athletes (Powerlifting, Strongman, Bodybuilding). It identifies structural bottlenecks in your kinematic chain by comparing your current performance against a **Theoretical Physics-Ideal** based on your unique skeletal levers.

![Header Preview](https://raw.githubusercontent.com/username/repo/main/assets/preview.png) *(Note: Add your generated image here)*

## 🔬 Scientific Logic: The "Leverage Penalty"

Unlike standard strength standards, this app uses a **Moment-Arm Estimation Engine**. 

*   **Physics Basis**: Torque ($\tau$) is calculated as $\tau = r \cdot F \cdot \sin(\theta)$. 
*   **The Adjustment**: If you have long limbs (e.g., "Ape" arms), your "Ideal Bench Press" is mathematically adjusted downwards to account for the increased moment arm and larger Range of Motion (ROM). Conversely, your "Ideal Deadlift" is adjusted upwards.
*   **Kinematic Diagnostics**: The app analyzes the ratio between primary lifts (Squat/Bench/Deadlift) and specific accessory diagnostics (Close-Grip Bench, Bulgarian Split Squats) to determine if your weakness is **Structural** (muscle mass) or **Stability**-based.

## ✨ Features

- 🌍 **Multi-language Support**: Full support for English and Italiano.
- 📏 **Dual Unit System**: Toggle between Metric (kg) and Imperial (lbs) seamlessly.
- 🧬 **Anthropometric Scaling**: Custom sliders for Arm and Femur length to personalize the analysis.
- 🌐 **Radar Charts**: Dynamic Plotly visualization of your current force output vs. theoretical potential.
- 📋 **Clinical Prescription**: Targeted exercise suggestions based on your specific "Weak Link".

## 🚀 Quick Start

### 1. Prerequisites
Ensure you have Python 3.9+ installed.

### 2. Installation
Clone the repository and install the dependencies:

```bash
git clone https://github.com/yourusername/weak-link-mapper.git
cd weak-link-mapper
pip install -r requirements.txt
```

### 3. Run the App
```bash
streamlit run app.py
```

## 🛠️ Built With
- **Streamlit**: For the interactive web interface.
- **Plotly**: For the high-fidelity radar charts.
- **Pandas/NumPy**: For biomechanical calculations.

## 📄 License
This project is licensed under the MIT License.

---
*Disclaimer: This tool provides theoretical estimations based on simplified biomechanical models. Always consult with a professional coach or physical therapist before making significant changes to your training program.*
