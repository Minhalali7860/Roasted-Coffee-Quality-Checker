# Roasted-Coffee-Quality-Predictor
TensorFlow based project that predicts coffee quality ("Good" or "Bad") using temperature and duration. Includes model training using Tensorflow, a Tkinter based UI for predictions, synthetic data generation, and a saved pretrained model for easy deployment.


This project predicts the quality of roasted coffee based on **temperature** and **duration** using a trained TensorFlow model.  
It also includes a modern **CustomTkinter GUI** for easy interaction.

---

## Features
- Machine learning model trained with TensorFlow
- Real time prediction using temperature and duration
- User friendly desktop GUI made with CustomTkinter
- Clean dark theme interface

---

## 🧩 Files
| File | Description |
|------|--------------|
| `data.py` | Generates or loads training data |
| `coffee_roast_model.keras` | Trained TensorFlow model |
| `training_notebook.ipynb` | Model training and evaluation |
| `main.py` | Coffee prediction GUI using CustomTkinter |

---

## 🖥️ How to Run
1. Clone this repository:
   ```bash
   git clone https://github.com/<your-username>/coffee-quality-predictor.git
   cd coffee-quality-predictor
   
2. Intall dependencies:
    ```bash
   pip install -r requirements.txt
    
3. Run main.py
   ```bash
   run main.py
