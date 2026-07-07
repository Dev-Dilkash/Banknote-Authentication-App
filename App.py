import streamlit as st
import pickle
import numpy as np

# 1. Page Configuration (Ye sabse upar hona zaroori hai)
st.set_page_config(page_title="Banknote Authentication | HY20", layout="centered", page_icon="💵")

# 2. Custom CSS for Premium Glassmorphism UI
st.markdown("""
<style>
    /* Main Background Gradient */
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    
    /* Header styling */
    h1, h2, h3, p {
        color: #1f2937 !important;
        font-family: 'Helvetica Neue', sans-serif;
    }

    /* Glassmorphism for Input Boxes */
    div[data-testid="stNumberInput"] {
        background: rgba(255, 255, 255, 0.4);
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.1);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border-radius: 15px;
        border: 1px solid rgba(255, 255, 255, 0.5);
        padding: 10px;
        transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
    }
    
    /* Fluid Hover Effect on Input Boxes */
    div[data-testid="stNumberInput"]:hover {
        transform: scale(1.02);
        background: rgba(255, 255, 255, 0.6);
        box-shadow: 0 12px 40px 0 rgba(31, 38, 135, 0.2);
    }

    /* Black text with slight white shadow inside input fields */
    input[type="number"] {
        color: black !important;
        text-shadow: 1px 1px 2px rgba(255,255,255,0.9);
        font-weight: 600;
        font-size: 16px;
    }

    /* Premium Gradient Button */
    div.stButton > button {
        background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);
        color: #111;
        border: none;
        border-radius: 20px;
        padding: 12px 24px;
        font-size: 18px;
        font-weight: bold;
        transition: all 0.3s ease-in-out;
        box-shadow: 0 4px 15px 0 rgba(67, 233, 123, 0.4);
    }
    
    /* Fluid Hover Effect on Button */
    div.stButton > button:hover {
        transform: translateY(-3px) scale(1.02);
        box-shadow: 0 8px 25px 0 rgba(67, 233, 123, 0.6);
        background: linear-gradient(135deg, #38f9d7 0%, #43e97b 100%);
    }
</style>
""", unsafe_allow_html=True)

# 3. Load Model and Scaler safely
try:
    with open('banknote_svm_model.pkl', 'rb') as model_file:
        model = pickle.load(model_file)
    with open('scaler.pkl', 'rb') as scaler_file:
        scaler = pickle.load(scaler_file)
except FileNotFoundError:
    st.error("Model files not found. Please ensure 'banknote_svm_model.pkl' and 'scaler.pkl' are in the same folder.")
    st.stop()

# 4. English UI Layout & Titles
st.title("💵 Banknote Authentication")
st.subheader("Team HY20 | Machine Learning Project")
st.write("Enter the extracted variance, skewness, curtosis, and entropy values below to verify the authenticity of the banknote.")
st.markdown("---")

# 5. User Input Fields 
col1, col2 = st.columns(2)
with col1:
    variance = st.number_input("Variance", format="%.4f", help="Variance of Wavelet Transformed image")
    skewness = st.number_input("Skewness", format="%.4f", help="Skewness of Wavelet Transformed image")
with col2:
    curtosis = st.number_input("Curtosis", format="%.4f", help="Curtosis of Wavelet Transformed image")
    entropy = st.number_input("Entropy", format="%.4f", help="Entropy of image")

st.markdown("---")

# 6. Prediction Logic
if st.button("Authenticate Banknote", use_container_width=True):
    # Convert inputs to array
    features = np.array([[variance, skewness, curtosis, entropy]])
    
    # Scale data
    features_scaled = scaler.transform(features)
    
    # Predict
    prediction = model.predict(features_scaled)
    
    # Display Result
    if prediction[0] == 0:
        st.success(" **AUTHENTIC**: The system has verified this banknote as REAL.")
    else:
        st.error(" **COUNTERFEIT**: The system has flagged this banknote as FAKE.")