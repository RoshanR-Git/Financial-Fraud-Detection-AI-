# Online Payment Fraud Detection

A Streamlit-based web application for detecting fraudulent online payment transactions using a trained LightGBM model.

---

## 🧠 About the Project
This project demonstrates a Machine Learning-powered fraud detection system wrapped in a Streamlit web interface.  
Users can input transaction details, and the app predicts whether a transaction is **fraudulent** or **legitimate**.

The model used (`.pkl` file) was pre-trained using LightGBM and is loaded inside the app for prediction.

---

## 🚀 Features
- Interactive Streamlit user interface.
- Real-time fraud prediction from user inputs.
- Uses a LightGBM model for high accuracy.
- Displays prediction probability and fraud risk level.
- Easy to deploy on Streamlit Cloud, Render, or Google Cloud Run.

---

## 📂 Project Structure
```
├── app.py                          # Main Streamlit app
├── model.pkl                       # Pre-trained LightGBM model
├── notebook.ipynb                  # Model training notebook
├── requirements.txt                # Python dependencies
└── README.md                       # Project documentation
```

---

## 🧩 Tech Stack
- **Python 3.10+**
- **Streamlit**
- **LightGBM**
- **Pandas**
- **Joblib**

---

## 🧾 Example Input Fields
- **step:** Time step of transaction  
- **type:** Transaction type (CASH_OUT, TRANSFER, etc.)  
- **amount:** Transaction amount  
- **oldbalanceOrg / newbalanceOrig:** Sender's balance before & after transaction  
- **oldbalanceDest / newbalanceDest:** Receiver's balance before & after transaction  
- **isFlaggedFraud:** Binary flag for suspicious transactions

---

## 🧮 Prediction Output
The model outputs:
- **Prediction:** Fraud / Legitimate  
- **Confidence Score:** Probability of fraud

---

## 🧰 Deployment Options
### ▶️ Streamlit Community Cloud (Recommended)
1. Push this repo to GitHub.
2. Visit [https://streamlit.io/cloud](https://streamlit.io/cloud)
3. Click **New app → Connect to GitHub → Select repo**
4. Set the main file as `app.py`
5. Deploy!

---

## 📜 requirements.txt
```
streamlit
pandas
lightgbm
joblib
```

---

## 🧠 Future Improvements
- Add feature importance visualization
- Include data preprocessing steps in UI
- Connect to real-time payment APIs

---
