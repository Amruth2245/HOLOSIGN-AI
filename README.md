# 🤟 HOLOSIGN – AI-Based Sign Language Recognition System

> **HOLOSIGN** is an AI-powered sign language recognition system that bridges the communication gap between hearing-impaired individuals and others. The project leverages **Computer Vision**, **Deep Learning**, and **Hand Gesture Recognition** to detect sign language gestures in real time, classify them accurately, and provide intelligent gesture-based interactions.

---

## 📌 Project Overview

HOLOSIGN is designed to recognize hand gestures captured through a webcam and classify them into corresponding sign language alphabets. The project follows a complete machine learning pipeline, starting from dataset collection to model training and real-time prediction.

The system consists of multiple modules that work together to create an efficient sign language recognition application.

---

# 🚀 Features

✅ Real-time hand detection using Computer Vision

✅ AI-powered sign language recognition

✅ Custom dataset collection

✅ Image preprocessing and normalization

✅ CNN-based Deep Learning model

✅ TensorFlow Lite model conversion

✅ Real-time alphabet prediction

✅ Gesture-based virtual mouse control

✅ Easy-to-train custom datasets

---

# 🏗️ Project Workflow

```
Webcam
   │
   ▼
Hand Detection
   │
   ▼
Dataset Collection
   │
   ▼
Image Preprocessing
   │
   ▼
CNN Model Training
   │
   ▼
Model (.h5)
   │
   ▼
TensorFlow Lite Conversion
   │
   ▼
Real-Time Prediction
   │
   ▼
Recognized Sign Language
```

---

# 📂 Project Structure

```
HOLOSIGN/
│
├── data/
│   ├── A
│   ├── B
│   ├── C
│   └── ...
│
├── MODEL/
│   ├── sign_model.h5
│   ├── sign_model.tflite
│   └── labels.txt
│
├── collect_images.py
├── aftertrain.py
├── model.py
├── sort.py
├── txt.py
├── HELLO.py
├── util.py
└── README.md
```

---

# 🧩 Modules

## 📸 Dataset Collection

The dataset collection module captures hand gesture images using a webcam and automatically stores them into their respective folders.

### Features

- 📷 Webcam image capture
- ✋ Hand detection
- 📂 Automatic folder creation
- 🖼️ White background generation
- 📁 Organized dataset storage

---

## 📊 Dataset Verification

The dataset verification module checks the number of images available in every gesture folder.

### Features

- 📈 Counts images per class
- 📁 Verifies dataset organization
- ✅ Ensures balanced dataset preparation

---

## 🧠 CNN Model Training

The training module builds a Convolutional Neural Network using TensorFlow/Keras.

### Model Pipeline

- Data Augmentation
- Image Rescaling
- CNN Architecture
- Batch Normalization
- Max Pooling
- Dropout
- Dense Layers
- Softmax Classification

### Output

- ✅ sign_model.h5
- ✅ labels.txt
- ✅ sign_model.tflite

---

## 🔄 TensorFlow Lite Conversion

The trained model is converted into TensorFlow Lite format for lightweight deployment.

### Benefits

- Faster inference
- Reduced model size
- Mobile deployment
- Edge device compatibility

---

## 🎯 Real-Time Prediction

The prediction module loads the trained model and predicts sign language alphabets in real time.

### Workflow

- Webcam Capture
- Hand Detection
- Image Cropping
- Image Normalization
- Model Prediction
- Confidence Score
- Alphabet Display

---

## 🖱️ Virtual Mouse Control

Apart from sign language recognition, HOLOSIGN also supports gesture-based computer interaction.

### Supported Gestures

🖱️ Move Mouse

👆 Left Click

👉 Right Click

👆👆 Double Click

📸 Screenshot Capture

---

# 🧠 Technologies Used

### Programming Language

- 🐍 Python

### Artificial Intelligence

- 🤖 TensorFlow
- 🧠 Keras

### Computer Vision

- 👁️ OpenCV
- ✋ MediaPipe
- 🤲 CVZone

### Numerical Computing

- 🔢 NumPy

### Automation

- 🖱️ PyAutoGUI
- 🎮 pynput

---

# ⚙️ Machine Learning Pipeline

```
Collect Images
      ↓
Prepare Dataset
      ↓
Train CNN Model
      ↓
Save Model (.h5)
      ↓
Generate Labels
      ↓
Convert to TFLite
      ↓
Load Model
      ↓
Predict Gesture
      ↓
Display Result
```

---

# 📈 Advantages

✨ Real-time Recognition

✨ High Accuracy

✨ Lightweight Deployment

✨ Easy Dataset Expansion

✨ User Friendly

✨ Gesture-Based Interaction

✨ Portable Model

---

# 🎯 Applications

🏥 Healthcare Communication

🏫 Educational Institutions

🏢 Smart Interactive Systems

🤖 Human-Computer Interaction

🧑‍🦽 Assistive Technology

📱 Mobile AI Applications

---

# 🔮 Future Enhancements

- 🎤 Speech Output
- 🌐 Multi-language Translation
- 📱 Android Application
- ☁️ Cloud Deployment
- 🤟 Dynamic Sentence Recognition
- 🧠 Transformer-based Gesture Recognition
- 🎥 Video Sign Translation

---

# 👨‍💻 Developed By

**Amruth B**

AI & Machine Learning Enthusiast

Passionate about Artificial Intelligence, Computer Vision, and Deep Learning.


