import streamlit as st
import tempfile
import pandas as pd
import joblib
import os
import ffmpeg

from extract_features import extract_features
from streamlit_mic_recorder import mic_recorder

# Load trained model
model = joblib.load("parkinsons_model.pkl")

st.set_page_config(
    page_title="Parkinson Voice Screening AI",
    page_icon="🩺",
    layout="centered"
)
with st.sidebar:
    st.title("🩺 About")

    st.write("""
This AI uses machine learning to analyze voice characteristics
associated with Parkinson's disease.

Developed by Abdul Wahab

Version 1.0
""")

    st.markdown("---")

    st.info(
        "Research Prototype\n\n"
        "Not intended for clinical diagnosis."
    )

st.markdown("""
<h1 style='text-align:center;'>🩺 Parkinson's Voice Screening System</h1>

<h3 style='text-align:center; color:#6C757D;'>
AI-Assisted Early Screening Prototype
</h3>

<p style='text-align:center;'>

<b>Developer:</b> Abdul Wahab &nbsp;&nbsp;&nbsp;|&nbsp;&nbsp;&nbsp;
<b>Model:</b> Random Forest &nbsp;&nbsp;&nbsp;|&nbsp;&nbsp;&nbsp;
<b>Version:</b> 1.0

</p>

<hr>
""", unsafe_allow_html=True)

st.info("""
🎤 **Instructions**

• Record your voice for **5–10 seconds**

• Speak naturally in a quiet room.

The AI will extract:

• Pitch

• Jitter

• Shimmer

• Harmonic-to-Noise Ratio (HNR)

to estimate Parkinson-related vocal characteristics.
""")

st.markdown("## 🎙 Voice Recording")

audio = mic_recorder(
    start_prompt="🎙 Start Recording",
    stop_prompt="⏹ Stop Recording",
    key="recorder"
)


temp_path = None

if audio:

    st.success("✅ Voice recorded successfully!")

    webm_path = tempfile.NamedTemporaryFile(delete=False, suffix=".webm").name

    with open(webm_path, "wb") as f:
        f.write(bytes(audio["bytes"]))

    wav_path = webm_path.replace(".webm", ".wav")

    ffmpeg.input(webm_path).output(
        wav_path,
        ar=44100,
        ac=1
    ).overwrite_output().run(quiet=True)

    temp_path = wav_path

st.markdown("---")

st.markdown("---")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("🧠 Model", "RF")

with col2:
    st.metric("📊 Evaluation", "Exploratory")

with col3:
    st.metric("🎵 Features", "4")

with col4:
    st.metric("🧪 Status", "Prototype")

st.markdown("---")

st.markdown("## 🔬 How It Works")

st.markdown("""
1. 🎤 Record your voice for 5–10 seconds.
2. ⚙️ The app extracts Pitch, Jitter, Shimmer, and HNR.
3. 🧠 A trained Random Forest model analyzes the features.
4. 📋 The AI predicts whether the voice resembles Parkinson's or a Healthy voice.
""")

if temp_path is not None:
    with st.spinner("Analyzing voice... Please wait."):
        # Extract features
        pitch, jitter, shimmer, hnr = extract_features(temp_path)

        # Create dataframe
        new_data = pd.DataFrame(
            [[pitch, jitter, shimmer, hnr]],
            columns=["Pitch", "Jitter", "Shimmer", "HNR"]
        )

        # Prediction
        prediction = model.predict(new_data)
        probability = model.predict_proba(new_data)
        confidence = probability.max() * 100

        st.subheader("📊 Voice Analysis Report")
        col1, col2 = st.columns(2)

        with col1:
            st.metric("🎵 Pitch", f"{pitch:.2f} Hz")
            st.metric("📈 Jitter", f"{jitter:.6f}")

        with col2:
            st.metric("📉 Shimmer", f"{shimmer:.6f}")
            st.metric("🔊 HNR", f"{hnr:.2f} dB")

        st.subheader("🩺 AI Screening Result")

        if prediction[0] == "Parkinson":
            st.error("🔴 Parkinson's Voice Detected")
        else:
            st.success("🟢 Healthy Voice")

        st.write(f"### Confidence: {confidence:.2f}%")
        st.progress(confidence / 100)

        try:
            os.remove(webm_path)
            os.remove(wav_path)
        except:
            pass

        st.markdown("---")

st.markdown("---")

st.caption("""
Research Prototype

This application is intended solely for educational and research purposes.

It should **not** be used as a substitute for professional medical diagnosis.

© 2026 Abdul Wahab
""")