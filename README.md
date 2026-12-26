# AgriDrive AI 🚜

### Smart Electric Tractor Operating Mode Classification Using KNN

## Project Overview
AgriDrive AI is a machine learning project that predicts the operating mode of an electric tractor based on different operating parameters.

The system uses the K-Nearest Neighbors (KNN) algorithm to classify tractor operation into three modes:
- Eco Mode
- Normal Mode
- Power Mode

## Technologies Used
- Python
- Machine Learning
- K-Nearest Neighbors (KNN)
- Pandas
- Scikit-learn
- Streamlit

## Input Parameters
- Soil Moisture
- Motor Current
- Tractor Speed
- Load
- Battery Level

## Model Performance
- Algorithm: KNN
- Dataset Size: 1000 rows
- Train-Test Split: 80:20
- Achieved Accuracy: 96.5%

**Note:** The current dataset contains simulated data. The reported accuracy is based on this dataset and does not represent validated real-world tractor performance.

## Project Files
- `app.py` – Streamlit application
- `AgriDrive_KNN_Model.pkl` – Trained KNN model

## How to Run

Install the required packages:

```bash
pip install streamlit pandas scikit-learn joblib
```

Run the application:

```bash
python -m streamlit run app.py
```

## Future Improvements
- Test with real tractor sensor data.
- Integrate ESP32-based sensors.
- Improve prediction using real field conditions.
- Develop a hardware-based prototype.

## Author
Thirumalaivasan T

B.Tech – Electrical and Electronics Engineering
