# 😷🟢 Mask Detector — With and without Mask Detector 🟢😷

> A tiny Streamlit app that detects whether a person in an uploaded image is wearing a mask — fun, simple, and emoji-packed! 🎉📸

---

## 🚀 What this repo is

- **Project:** Simple mask detection demo using a small CNN model. 🧠🖼️
- **Entry point:** `app.py` (run with Streamlit). ▶️
- **Model file:** `best_model.pth` — required for predictions. 🗂️

---

## ✅ Features

- Upload an image and the app will tell you whether a mask is detected. 😷➡️✅ / ❌
- Runs on CPU (by default) using PyTorch. 🖥️🐍

---

## 🛠️ Prerequisites

- Python 3.8+ recommended. 🐍
- A working Python environment with pip. 📦

---

## 🧩 Install

1. Create a virtualenv (optional but recommended):

```bash
python -m venv venv
venv\Scripts\activate    # Windows
# source venv/bin/activate  # macOS / Linux
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🧪 Run the app

Start the Streamlit app with:

```bash
streamlit run "e:\Pytorch\With and without Mask Detector\app.py"
```

Then open the URL shown in your terminal (usually http://localhost:8501). 🌐

---

## 📂 Files to keep an eye on

- `app.py` — Streamlit UI and prediction logic. 💡
- `architecture.py` — model definition used to reconstruct the network to load `best_model.pth`. 🏗️
- `best_model.pth` — trained weights used for inference (must be present). 🧾

---

## ⚠️ Troubleshooting

- If you see errors loading `best_model.pth`, ensure the model class in `architecture.py` matches the architecture used to create the checkpoint. 🔁
- If Streamlit crashes when no file is uploaded, ensure you have the latest `app.py` where the image is shown only after upload. 🧩
- If PyTorch import fails on Windows, confirm your Python and PyTorch versions are compatible and consider installing the correct `torch` wheel from the official site. 🧰

---

## 🙏 Credits & Notes

- This demo is educational — accuracy depends on the model used. Treat results as indicative, not authoritative. 📊

---

If you'd like, I can also add an example test image folder, or expand the README with screenshots and a small demo GIF. Want that? 😄📸
