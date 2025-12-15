# 🎵 Music Generation with AI

An **AI-powered music generation system** that learns musical patterns from classical MIDI files and generates new music compositions using **Deep Learning (LSTM networks)**.

This project is developed as part of the **CodeAlpha – Artificial Intelligence Internship**.

---

## 🚀 Project Highlights

* 🎹 Uses **classical MIDI music** as training data
* 🧠 Deep Learning model based on **LSTM (RNN)**
* 🎼 Learns musical structure, notes, and patterns
* 🔁 Generates new music sequences automatically
* 💾 Outputs generated music in **MIDI format**
* ⚙️ Fully reproducible training & generation pipeline

---

## 🧠 Technologies Used

| Category             | Tools             |
| -------------------- | ----------------- |
| Programming Language | Python            |
| AI / Deep Learning   | TensorFlow (LSTM) |
| Music Processing     | music21           |
| Numerical Computing  | NumPy             |

---

## 📁 Project Structure

```
CodeAlpha_Music_Generation_AI/
│
├── data/
│   ├── midi_files/          # Training MIDI files
│   └── notes.pkl            # Extracted notes
│
├── generated_music/
│   └── generated_output.mid # AI-generated music
│
├── app/
│   ├── preprocess.py        # MIDI → note sequences
│   ├── train.py             # LSTM model training
│   └── generate.py          # Music generation
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation & Setup

### 🔹 Prerequisites

* **Python 3.10** (TensorFlow compatible)
* Virtual environment recommended

---

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/CodeAlpha_Music_Generation_AI.git
cd CodeAlpha_Music_Generation_AI
```

---

### 2️⃣ Create & Activate Virtual Environment

```bash
py -3.10 -m venv venv
venv\Scripts\activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🎹 Dataset Preparation

1. Download **10–20 classical piano MIDI files**
   Source: [https://www.classicalmidi.co.uk/](https://www.classicalmidi.co.uk/)

2. Place all `.mid` or `.midi` files inside:

```
data/midi_files/
```

---

## ▶️ How to Run the Project

### Step 1: Preprocess MIDI Files

```bash
python app/preprocess.py
```

✔ Extracts notes & chords from MIDI files

---

### Step 2: Train the AI Model

```bash
python app/train.py
```

✔ Trains an LSTM-based neural network

---

### Step 3: Generate Music

```bash
python app/generate.py
```

✔ Generates a new MIDI file

📁 Output file:

```
generated_music/generated_output.mid
```

Open it using **VLC, Windows Media Player, or any MIDI player** 🎧

---

## 🎯 Internship Task Coverage

**Task Name:** Music Generation with AI
**Domain:** Artificial Intelligence
**Internship:** CodeAlpha

### Requirements Fulfilled

* ✔ MIDI dataset collection
* ✔ Data preprocessing using `music21`
* ✔ LSTM-based deep learning model
* ✔ AI-generated music sequences
* ✔ MIDI output generation

---

## 🔮 Future Enhancements

* 🎶 Web-based music player UI
* 🔊 MIDI → Audio (WAV/MP3) conversion
* 🤖 Transformer-based music models
* ☁️ Cloud deployment for live demo

---

## 👨‍💻 Author

**Kushal K**
BCA Student | AI & ML Enthusiast

* GitHub: [https://github.com/Kushal-29](https://github.com/Kushal-29)
* LinkedIn: [https://www.linkedin.com/in/kushal-k2908/](https://www.linkedin.com/in/kushal-k2908/)

---

## ⭐ Acknowledgements

* CodeAlpha Internship Program
* music21 Library
* TensorFlow & Open Source Community

---

🔥 *If you like this project, please ⭐ the repository!*

---
