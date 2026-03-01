# 👁️ God’s Eye – AI Vision Assistant for the Visually Impaired

## 🚀 Overview
God’s Eye is an AI-powered vision system designed to assist visually impaired people by describing their surroundings in real time.

This project combines Computer Vision, Deep Learning, and Voice Output to provide intelligent environmental understanding.

---

## 🎯 Problem Statement
Visually impaired individuals often face challenges in:
- Understanding their surroundings
- Reading printed text
- Identifying people nearby
- Navigating safely

This system helps solve these problems using AI.

---

## 🧠 Key Features

### 🔹 1. Real-Time Object Detection
Uses YOLO model to detect objects from live camera feed.

### 🔹 2. Scene Understanding (Vision Language Model - VLM)
Generates meaningful descriptions of the environment.

### 🔹 3. Optical Character Recognition (OCR)
Reads printed text using Tesseract OCR.

### 🔹 4. Facial Recognition
Recognizes known individuals using face recognition models.

### 🔹 5. Voice Assistance
Converts AI-generated text into speech output.

---

## ⚙️ Tech Stack

- Python
- OpenCV
- YOLO
- Vision Language Model (VLM)
- Tesseract OCR
- face_recognition (dlib)
- gTTS / Text-to-Speech

---

## 🏗️ How It Works

1. Webcam captures live video.
2. Frames are processed using:
   - Object detection
   - Scene captioning (VLM)
   - OCR (if text detected)
   - Face recognition (if face detected)
3. The final output is converted into speech.
4. The user receives real-time audio feedback.

---

## ▶️ Installation & Run

### Step 1: Clone the Repository
```bash
git clone https://github.com/Arava-Sukeerthan/god-s_eye.git
cd god-s_eye
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run the Project
```bash
python main.py
```

---

## 📌 Future Improvements
- Lightweight VLM for low-end systems
- Offline speech synthesis
- Mobile integration
- Edge-device optimization

---

## 👨‍💻 Developed By
**Sukeerthan Arava**