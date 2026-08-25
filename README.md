# Parkinson's Voice Screening AI

An educational machine-learning research prototype that analyzes acoustic voice characteristics associated with Parkinson's disease.

**Developer:** Abdul Wahab  
**Version:** 1.0  
**Model:** Random Forest classifier  
**Application:** Streamlit

## Live application

**Public demo:** [Launch Parkinson's Voice Screening AI](https://parkinsons-voice-screening-ai.streamlit.app/)

> [!WARNING]
> This project is not a medical device and does not diagnose Parkinson's disease. Its output is a preliminary model-based screening result intended only for education and research. Anyone concerned about Parkinson's disease should consult a qualified medical professional.

## Overview

Parkinson's disease can affect phonation and vocal stability. This project investigates whether four measurable acoustic characteristics—pitch, jitter, shimmer, and Harmonic-to-Noise Ratio (HNR)—can be used by a machine-learning model to distinguish voice patterns associated with Parkinson's disease from healthy voice patterns.

The application lets a user record a short voice sample through the browser. It converts the recording to a standardized WAV file, extracts acoustic measurements with Parselmouth/Praat, and passes the measurements to a trained Random Forest classifier.

## Application workflow

```mermaid
flowchart TD
    A[Browser microphone] --> B[WebM recording]
    B --> C[FFmpeg conversion]
    C --> D[Mono WAV at 44.1 kHz]
    D --> E[Parselmouth and Praat]
    E --> F[Pitch, Jitter, Shimmer, HNR]
    F --> G[Random Forest screening result]
```

## Acoustic features

| Feature | Description | Display unit |
| --- | --- | --- |
| Pitch | Mean fundamental frequency of the recorded voice | Hz |
| Jitter | Local cycle-to-cycle variation in fundamental frequency | Ratio |
| Shimmer | Local cycle-to-cycle variation in amplitude | Ratio |
| HNR | Ratio of harmonic energy to noise in the signal | dB |

The application preserves this exact model-input order:

```text
Pitch, Jitter, Shimmer, HNR
```

## Dataset

The model was developed using selected acoustic measurements from the [Oxford Parkinson's Disease Detection Dataset](https://archive.ics.uci.edu/dataset/174/parkinsons) in the UCI Machine Learning Repository.

According to UCI, the dataset contains approximately 195 voice recordings from 31 individuals, including 23 people with Parkinson's disease. It provides biomedical voice measurements and a binary health-status label. The original dataset includes a broader set of measurements; this prototype uses four acoustic inputs.

Dataset citation:

> Little, M. (2007). *Parkinsons* [Dataset]. UCI Machine Learning Repository. [https://doi.org/10.24432/C59C74](https://doi.org/10.24432/C59C74)

The dataset is published under the [Creative Commons Attribution 4.0 International licence](https://creativecommons.org/licenses/by/4.0/).

## Machine-learning model

The application uses a serialized `RandomForestClassifier` trained with four input features:

```text
Pitch
Jitter
Shimmer
HNR
```

The model returns:

- A predicted class label.
- A `predict_proba()` score used by the interface as model confidence.

The confidence score is not the medical probability that a person has Parkinson's disease. It only represents the classifier's confidence under its learned statistical model.

## Evaluation status

The application currently displays an accuracy figure of **85.6%**. However, the original training and evaluation procedure—including the train/test splitting method, random seed, cross-validation protocol, confusion matrix, and subject-level separation—has not yet been documented in this repository.

Therefore:

- The 85.6% figure should be treated as a provisional project metric.
- It must not be described as clinical accuracy.
- It is not independently reproducible from the current publication files.
- Formal sensitivity, specificity, precision, recall, F1-score, ROC-AUC, and calibration results have not yet been reported.

## Physician usability testing

Approximately 10 physicians have used the prototype and provided positive usability feedback. This represents informal real-world usability testing, not a controlled clinical study or clinical validation.

## Project structure

```text
Parkinson-Voice-Screening-AI/
├── app.py
├── extract_features.py
├── parkinsons_model.pkl
├── requirements.txt
├── packages.txt
├── .gitignore
└── README.md
```

## Local installation

### Prerequisites

- Python 3.14.5
- FFmpeg executable available on the system PATH
- A modern browser with microphone access

`ffmpeg-python` is only a Python wrapper. Installing it does not install the FFmpeg executable.

### Setup on Windows

Clone or download the repository, open PowerShell in the project folder, and run:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Confirm that FFmpeg is available:

```powershell
ffmpeg -version
```

Start the application:

```powershell
python -m streamlit run app.py
```

Streamlit will display a local address, normally:

```text
http://localhost:8501
```

## Using the application

1. Allow microphone access in the browser.
2. Select **Start Recording**.
3. Record your voice for 5–10 seconds in a quiet environment.
4. Select **Stop Recording**.
5. Wait while the application converts and analyzes the audio.
6. Review the extracted acoustic measurements and preliminary screening result.

Temporary WebM and WAV files are created during processing. The current application attempts to delete them after analysis.

## Deployment note

The public application is deployed on Streamlit Community Cloud using Python 3.14:

**[https://parkinsons-voice-screening-ai.streamlit.app/](https://parkinsons-voice-screening-ai.streamlit.app/)**

The application requires both the `ffmpeg-python` package and the system-level FFmpeg executable. `requirements.txt` declares the Python dependencies, while `packages.txt` instructs Streamlit Community Cloud to install FFmpeg in its Linux environment.

## Limitations

- The UCI dataset is small and contains multiple recordings from the same individuals.
- The original evaluation method is currently unknown. If recordings from the same person appeared in both training and testing sets, the reported performance could be inflated by subject leakage.
- The original UCI measurements were obtained from controlled voice recordings. The browser application's natural-speech prompt and recording conditions may not reproduce that protocol.
- The equivalence between the original dataset's measurement procedures and the current Parselmouth/Praat extraction pipeline has not been formally validated.
- Microphone quality, background noise, language, age, sex, accent, health conditions, and recording environment may affect the extracted measurements.
- The model has not been clinically validated on a large, independent, demographically diverse population.
- The model confidence output is not calibrated as an individual medical-risk estimate.
- A healthy output cannot rule out Parkinson's disease, and a Parkinson-related output cannot confirm it.

## Responsible use and privacy

- Do not use the application to make treatment or diagnosis decisions.
- Do not upload patient-identifiable information or confidential medical records to a public deployment.
- Obtain appropriate consent and ethical approval before conducting formal research with human participants.
- Public reporting should distinguish informal physician feedback from clinical validation.

## Future research

- Publish a reproducible training and evaluation pipeline.
- Evaluate the model with subject-wise train/test separation and cross-validation.
- Report confusion matrices, sensitivity, specificity, F1-score, ROC-AUC, and confidence intervals.
- Standardize the recording task and acoustic feature-extraction protocol.
- Test the system on larger and independent datasets.
- Investigate performance across languages, accents, sexes, ages, microphones, and recording environments.
- Study generalization to Pakistani and Urdu-speaking populations.
- Examine algorithmic bias and model calibration.
- Conduct formal clinical validation only with appropriate institutional and ethical oversight.

## Technology stack

- Python
- Streamlit
- Random Forest / scikit-learn
- Pandas and NumPy
- Joblib
- Parselmouth / Praat
- FFmpeg and `ffmpeg-python`
- `streamlit-mic-recorder`

## Author

Developed by **Abdul Wahab** as an educational machine-learning and voice-analysis research project.

© 2026 Abdul Wahab
