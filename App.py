import streamlit as st
import streamlit.components.v1 as components
import pickle
import numpy as np
import time
import uuid

# 1. Page Configuration
st.set_page_config(page_title="Banknote Authentication | HY20", layout="wide", page_icon="💵")

# 2. Custom CSS for Premium UI & Animations
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,300;0,400;1,400&family=Poppins:wght@300;400;500&display=swap');

    /* Force Dark Background */
    .stApp {
        background-color: #0d0d0d !important;
        background-image: radial-gradient(circle at 50% 50%, #1a1a1a 0%, #050505 80%) !important;
        color: #e0e0e0; overflow-x: hidden;
    }
    .block-container { padding-top: 1rem !important; max-width: 1200px; }

    /* Top Left Brand Name */
    .brand-header {
        position: absolute; top: 20px; left: 20px; font-family: 'Poppins', sans-serif;
        font-weight: 300; font-size: 16px; color: #f2f2f2; letter-spacing: 1px; z-index: 50;
    }

    /* Floating Team Labels (Magnet Effect) */
    .team-label {
        position: absolute; display: inline-flex; align-items: center; gap: 12px;
        padding: 8px 18px; background: rgba(30, 30, 30, 0.4); border: 1px solid rgba(229, 193, 133, 0.2);
        border-radius: 40px; color: #e5c185; font-family: 'Poppins', sans-serif; font-size: 13px;
        backdrop-filter: blur(8px); -webkit-backdrop-filter: blur(8px);
        transition: transform 0.2s ease-out, background 0.4s ease; z-index: 40;
    }
    .team-label .dot {
        width: 22px; height: 22px; border-radius: 50%; background: rgba(229, 193, 133, 0.15);
        border: 1px solid #e5c185; display: flex; justify-content: center; align-items: center;
        font-size: 12px; color: #e5c185;
    }

    /* Subtexts & Main Titles */
    .subtext-area { position: absolute; font-family: 'Poppins', sans-serif; font-size: 12px; color: #888; font-weight: 300; line-height: 1.6; z-index: 40; }
    .subtext-area strong { color: #e5c185; font-weight: 400; }
    .main-hero-title { font-family: 'Playfair Display', serif; font-size: 7vw; color: #e5c185; font-weight: 300; line-height: 1.1; text-align: center; margin-top: 80px; margin-bottom: 80px; letter-spacing: -1px; position: relative; z-index: 30; }
    .main-hero-title .offset-text { margin-left: 15%; display: block; color: #f5dfba; }

    /* Input Box Formatting */
    div[data-testid="stNumberInput"] { transition: transform 0.4s ease !important; }
    div[data-testid="stNumberInput"]:hover { transform: scale(1.05) !important; }
    div[data-baseweb="input"] { background-color: #111 !important; border: 1px solid rgba(229, 193, 133, 0.3) !important; border-radius: 8px !important; transition: all 0.4s ease !important; }
    div[data-testid="stNumberInput"]:hover div[data-baseweb="input"] { border-color: #e5c185 !important; box-shadow: 0 0 20px rgba(229, 193, 133, 0.5) !important; }
    div[data-baseweb="input"]:focus-within { border-color: #e5c185 !important; box-shadow: 0 0 20px rgba(229, 193, 133, 0.5) !important; }
    input[type="number"] { color: #e5c185 !important; font-family: 'Poppins', sans-serif; background-color: transparent !important; }
    .stNumberInput > label { color: #aaaaaa !important; font-family: 'Poppins', sans-serif; font-weight: 300; transition: color 0.4s ease !important; }
    div[data-testid="stNumberInput"]:hover > label { color: #e5c185 !important; }

    /* Button Styling */
    div.stButton > button { background: rgba(20, 20, 20, 0.8) !important; color: #e5c185 !important; border: 1px solid rgba(229, 193, 133, 0.5) !important; border-radius: 40px !important; padding: 12px 24px !important; font-size: 16px !important; font-family: 'Poppins', sans-serif !important; transition: all 0.4s ease !important; width: 100% !important; }
    div.stButton > button:hover { transform: scale(1.05) !important; background: #e5c185 !important; color: #000000 !important; box-shadow: 0 0 20px rgba(229, 193, 133, 0.4) !important; }

    /* Loading Overlay */
    .loading-overlay { position: fixed; top: 0; left: 0; width: 100vw; height: 100vh; background: rgba(5, 5, 5, 0.9); backdrop-filter: blur(15px); -webkit-backdrop-filter: blur(15px); z-index: 9999; display: flex; flex-direction: column; justify-content: center; align-items: center; }
    .lamp-glow { width: 12px; height: 120px; background: #ffeba1; border-radius: 20px; animation: lampBlink 1.2s infinite alternate ease-in-out; }
    @keyframes lampBlink { 0% { opacity: 0.2; box-shadow: 0 0 5px #e5c185; } 100% { opacity: 1; box-shadow: 0 0 40px #ffc107, 0 0 80px #ff9800, 0 0 120px #e5c185; } }
</style>
""", unsafe_allow_html=True)

# 3. Custom Hero Section
hero_html = """
<div style="position: relative; width: 100%; height: 500px; overflow: hidden; margin-bottom: 20px;">
<div class="brand-header">Built by TEAM HY20</div>
<div class="subtext-area" style="top: 30%; left: 5%; width: 220px;">
<span style="font-size: 16px; color: #fff; margin-bottom: 5px; display:block;">✦ <strong>Machine Learning</strong></span>
Advanced algorithmic model designed for cozying up your financial security with high precision verification.
</div>
<div class="subtext-area" style="top: 55%; right: 5%; width: 220px; text-align: right;">
<span style="font-size: 16px; color: #fff; margin-bottom: 5px; display:block;"><strong>Feature Extraction</strong> ✦</span>
Analyzing core parameters creating a diffused ambient glow of secure data integrity.
</div>
<div id="team-dilkash" class="team-label" style="top: 15%; right: 18%;"><div class="dot">↗</div> Dilkash</div>
<div id="team-haniya" class="team-label" style="top: 45%; left: 25%;"><div class="dot">↗</div> Haniya</div>
<div id="team-aaliya" class="team-label" style="bottom: 10%; left: 15%;"><div class="dot">↗</div> Aaliya</div>
<div id="team-shabnam" class="team-label" style="bottom: 25%; right: 22%;"><div class="dot">↗</div> Shabnam</div>
<div class="main-hero-title">Banknote <br> <span class="offset-text">Authentication</span></div>
</div>
"""
st.markdown(hero_html, unsafe_allow_html=True)

# =====================================================================
# INVISIBLE JAVASCRIPT INJECTOR (Magnet + Global Close Button Fix)
# =====================================================================
components.html("""
<script>
    const doc = window.parent.document;
    if (!doc.window_global_listeners_attached) {
        
        // 1. MAGNET LOGIC
        doc.addEventListener('mousemove', (e) => {
            const labels = doc.querySelectorAll('.team-label');
            labels.forEach(label => {
                const rect = label.getBoundingClientRect();
                const centerX = rect.left + rect.width / 2;
                const centerY = rect.top + rect.height / 2;
                const distX = centerX - e.clientX;
                const distY = centerY - e.clientY;
                const distance = Math.sqrt(distX * distX + distY * distY);
                if (distance < 150) {
                    const pushForce = 150 - distance;
                    const angle = Math.atan2(distY, distX);
                    const pushX = Math.cos(angle) * pushForce * 1.5;
                    const pushY = Math.sin(angle) * pushForce * 1.5;
                    label.style.transform = `translate(${pushX}px, ${pushY}px)`;
                } else {
                    label.style.transform = `translate(0px, 0px)`;
                }
            });
        });

        // 2. UNIVERSAL CLOSE MODAL LOGIC (100% Reliable for all runs)
        doc.addEventListener('click', (e) => {
            if (e.target && e.target.classList.contains('close-icon')) {
                const modal = e.target.closest('.modal-bg');
                if (modal) {
                    modal.style.transition = 'opacity 0.4s ease';
                    modal.style.opacity = '0';
                    setTimeout(() => { modal.style.display = 'none'; }, 400);
                }
            }
        });

        doc.window_global_listeners_attached = true;
    }
</script>
""", height=0, width=0)
# =====================================================================

# 4. Load Model and Scaler safely
try:
    with open('banknote_svm_model.pkl', 'rb') as model_file:
        model = pickle.load(model_file)
    with open('scaler.pkl', 'rb') as scaler_file:
        scaler = pickle.load(scaler_file)
except FileNotFoundError:
    st.error("Model files not found. Please ensure 'banknote_svm_model.pkl' and 'scaler.pkl' are in the same folder.")
    st.stop()

# 5. User Input Fields 
st.markdown("<div style='max-width: 900px; margin: 0 auto; margin-top: 50px;'>", unsafe_allow_html=True)
col1, col2 = st.columns(2)
with col1:
    variance = st.number_input("Variance", format="%.4f")
    skewness = st.number_input("Skewness", format="%.4f")
with col2:
    curtosis = st.number_input("Curtosis", format="%.4f")
    entropy = st.number_input("Entropy", format="%.4f")
st.markdown("</div>", unsafe_allow_html=True)
st.markdown("<br><br>", unsafe_allow_html=True)

# 6. Button
b_col1, b_col2, b_col3 = st.columns([1, 2, 1]) 
with b_col2:
    btn_clicked = st.button("Authenticate Asset", use_container_width=True)

# 7. Prediction Logic, Loading, Sounds & Modal
if btn_clicked:
    # Har baar jab button dabega, ye ek UNIQUE id generate karega
    run_id = str(uuid.uuid4().hex)
    
    overlay = st.empty()
    overlay.markdown("""
    <div class="loading-overlay">
        <div class="lamp-glow"></div>
        <p style="color: #e5c185; font-family: 'Poppins', sans-serif; font-size: 14px; letter-spacing: 3px; margin-top: 40px;">IGNITING SYSTEM...</p>
    </div>
    """, unsafe_allow_html=True)
    
    time.sleep(4.5)
    overlay.empty()

    features = np.array([[variance, skewness, curtosis, entropy]])
    features_scaled = scaler.transform(features)
    prediction = model.predict(features_scaled)
    
    with b_col2:
        if prediction[0] == 0:
            # UNIQUE ID ko modal ke div id me daal diya hai
            authentic_html = f"""
            <audio autoplay>
                <source src="https://assets.mixkit.co/active_storage/sfx/2013/2013-preview.mp3?v={run_id}" type="audio/mpeg">
            </audio>

            <style>
                @keyframes popUpPremium {{ 0% {{ transform: translateY(30px) scale(0.9); opacity: 0; }} 100% {{ transform: translateY(0) scale(1); opacity: 1; }} }}
                @keyframes fadeIn {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}
                @keyframes popUpScale {{ 0% {{ transform: scale(0.8); opacity: 0; }} 100% {{ transform: scale(1); opacity: 1; }} }}
                @keyframes rotateLight {{ 100% {{ transform: rotate(360deg); }} }}

                .premium-auth-inline {{
                    background: linear-gradient(145deg, rgba(20,20,20,0.9), rgba(5,5,5,0.95));
                    border: 1px solid rgba(76, 175, 80, 0.4); border-radius: 20px; padding: 30px; text-align: center;
                    box-shadow: 0 15px 35px rgba(76, 175, 80, 0.15), inset 0 0 25px rgba(76, 175, 80, 0.05);
                    animation: popUpPremium 0.6s cubic-bezier(0.68, -0.55, 0.265, 1.55) forwards; margin-top: 10px;
                    transition: transform 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275), box-shadow 0.4s ease, border 0.4s ease; cursor: pointer;
                }}
                .premium-auth-inline:hover {{ transform: scale(1.06) translateY(-5px); border: 1px solid rgba(76, 175, 80, 0.8); box-shadow: 0 25px 45px rgba(76, 175, 80, 0.3), inset 0 0 35px rgba(76, 175, 80, 0.15); }}
                .inline-title-green {{ background: linear-gradient(90deg, #4caf50, #81c784); -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-family: 'Poppins', sans-serif; font-size: 26px; font-weight: 600; margin: 10px 0 5px 0; letter-spacing: 2px; }}

                .modal-bg {{ position: fixed; top: 0; left: 0; width: 100vw; height: 100vh; background: rgba(0, 0, 0, 0.85); backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px); z-index: 99999; display: flex; justify-content: center; align-items: center; animation: fadeIn 0.4s ease forwards; }}
                .rotating-border-green {{ position: relative; width: 90%; max-width: 550px; border-radius: 24px; padding: 4px; overflow: hidden; animation: popUpScale 0.5s cubic-bezier(0.175, 0.885, 0.32, 1.275) forwards; box-shadow: 0 0 30px rgba(76, 175, 80, 0.2); }}
                .rotating-border-green::before {{ content: ''; position: absolute; top: -50%; left: -50%; width: 200%; height: 200%; background: conic-gradient(transparent, transparent, transparent, #4caf50); animation: rotateLight 2.5s linear infinite; }}
                .rotating-border-green::after {{ content: ''; position: absolute; top: -50%; left: -50%; width: 200%; height: 200%; background: conic-gradient(transparent, transparent, transparent, #4caf50); animation: rotateLight 2.5s linear infinite; animation-delay: -1.25s; }}
                .modal-content-inner {{ position: relative; z-index: 2; background: linear-gradient(145deg, #111, #050505); border-radius: 20px; padding: 50px 40px; text-align: center; }}
                .close-icon {{ position: absolute; top: 15px; right: 25px; font-size: 32px; color: #666; cursor: pointer; transition: 0.3s; font-family: 'Poppins', sans-serif; font-weight: 300; line-height: 1; z-index: 3;}}
                .close-icon:hover {{ color: #fff; transform: scale(1.2); }}
            </style>
            
            <div class="premium-auth-inline">
                <div style="font-size: 45px; filter: drop-shadow(0px 0px 15px rgba(76, 175, 80, 0.8)); margin-bottom: 5px;">🛡️</div>
                <div class="inline-title-green">AUTHENTIC TENDER</div>
                <p style="color: #999; font-family: 'Poppins', sans-serif; font-size: 14px; font-weight: 300; line-height: 1.5;">The mathematical structure matches original parameters perfectly. Asset verified securely.</p>
            </div>

            <div class="modal-bg" id="modal-{run_id}">
                <div class="rotating-border-green">
                    <div class="modal-content-inner">
                        <div class="close-icon" title="Close">&times;</div>
                        <div style="font-size: 60px; filter: drop-shadow(0px 0px 20px rgba(76, 175, 80, 0.9));">🛡️</div>
                        <div class="inline-title-green" style="font-size: 30px;">AUTHENTIC TENDER</div>
                        <p style="color: #aaa; font-family: 'Poppins', sans-serif; font-size: 15px; font-weight: 300; line-height: 1.6; margin-top: 10px;">The mathematical structure matches original parameters perfectly. <br>Asset has been verified securely.</p>
                    </div>
                </div>
            </div>
            """
            st.markdown(authentic_html, unsafe_allow_html=True)
            
        else:
            fake_html = f"""
            <audio autoplay>
                <source src="https://assets.mixkit.co/active_storage/sfx/2869/2869-preview.mp3?v={run_id}" type="audio/mpeg">
            </audio>

            <style>
                @keyframes popUpPremium {{ 0% {{ transform: translateY(30px) scale(0.9); opacity: 0; }} 100% {{ transform: translateY(0) scale(1); opacity: 1; }} }}
                @keyframes fadeIn {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}
                @keyframes popUpScale {{ 0% {{ transform: scale(0.8); opacity: 0; }} 100% {{ transform: scale(1); opacity: 1; }} }}
                @keyframes rotateLight {{ 100% {{ transform: rotate(360deg); }} }}

                .premium-fake-inline {{
                    background: linear-gradient(145deg, rgba(20,20,20,0.9), rgba(5,5,5,0.95));
                    border: 1px solid rgba(244, 67, 54, 0.4); border-radius: 20px; padding: 30px; text-align: center;
                    box-shadow: 0 15px 35px rgba(244, 67, 54, 0.15), inset 0 0 25px rgba(244, 67, 54, 0.05);
                    animation: popUpPremium 0.6s cubic-bezier(0.68, -0.55, 0.265, 1.55) forwards; margin-top: 10px;
                    transition: transform 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275), box-shadow 0.4s ease, border 0.4s ease; cursor: pointer;
                }}
                .premium-fake-inline:hover {{ transform: scale(1.06) translateY(-5px); border: 1px solid rgba(244, 67, 54, 0.8); box-shadow: 0 25px 45px rgba(244, 67, 54, 0.3), inset 0 0 35px rgba(244, 67, 54, 0.15); }}
                .inline-title-red {{ background: linear-gradient(90deg, #f44336, #e57373); -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-family: 'Poppins', sans-serif; font-size: 26px; font-weight: 600; margin: 10px 0 5px 0; letter-spacing: 2px; }}

                .modal-bg {{ position: fixed; top: 0; left: 0; width: 100vw; height: 100vh; background: rgba(0, 0, 0, 0.85); backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px); z-index: 99999; display: flex; justify-content: center; align-items: center; animation: fadeIn 0.4s ease forwards; }}
                .rotating-border-red {{ position: relative; width: 90%; max-width: 550px; border-radius: 24px; padding: 4px; overflow: hidden; animation: popUpScale 0.5s cubic-bezier(0.175, 0.885, 0.32, 1.275) forwards; box-shadow: 0 0 30px rgba(244, 67, 54, 0.2); }}
                .rotating-border-red::before {{ content: ''; position: absolute; top: -50%; left: -50%; width: 200%; height: 200%; background: conic-gradient(transparent, transparent, transparent, #f44336); animation: rotateLight 2.5s linear infinite; }}
                .rotating-border-red::after {{ content: ''; position: absolute; top: -50%; left: -50%; width: 200%; height: 200%; background: conic-gradient(transparent, transparent, transparent, #f44336); animation: rotateLight 2.5s linear infinite; animation-delay: -1.25s; }}
                .modal-content-inner {{ position: relative; z-index: 2; background: linear-gradient(145deg, #111, #050505); border-radius: 20px; padding: 50px 40px; text-align: center; }}
                .close-icon {{ position: absolute; top: 15px; right: 25px; font-size: 32px; color: #666; cursor: pointer; transition: 0.3s; font-family: 'Poppins', sans-serif; font-weight: 300; line-height: 1; z-index: 3;}}
                .close-icon:hover {{ color: #fff; transform: scale(1.2); }}
            </style>
            
            <div class="premium-fake-inline">
                <div style="font-size: 45px; filter: drop-shadow(0px 0px 15px rgba(244, 67, 54, 0.8)); margin-bottom: 5px;">⚠️</div>
                <div class="inline-title-red">COUNTERFEIT DETECTED</div>
                <p style="color: #999; font-family: 'Poppins', sans-serif; font-size: 14px; font-weight: 300; line-height: 1.5;">Critical anomalies found in the variance and skewness data. Verification failed.</p>
            </div>

            <div class="modal-bg" id="modal-{run_id}">
                <div class="rotating-border-red">
                    <div class="modal-content-inner">
                        <div class="close-icon" title="Close">&times;</div>
                        <div style="font-size: 60px; filter: drop-shadow(0px 0px 20px rgba(244, 67, 54, 0.9));">⚠️</div>
                        <div class="inline-title-red" style="font-size: 30px;">COUNTERFEIT DETECTED</div>
                        <p style="color: #aaa; font-family: 'Poppins', sans-serif; font-size: 15px; font-weight: 300; line-height: 1.6; margin-top: 10px;">Critical anomalies found in the variance and skewness data. <br>Verification completely failed.</p>
                    </div>
                </div>
            </div>
            """
            st.markdown(fake_html, unsafe_allow_html=True)
