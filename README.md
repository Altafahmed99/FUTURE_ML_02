# 🎫 FUTURE_ML_02 — Support Ticket Classification System

An ML-powered system that automatically classifies customer support tickets into categories and assigns priority levels (High / Medium / Low). Built with Scikit-learn, NLTK, and FastAPI.

> **FutureInterns Machine Learning Track — Task 02** | [Syed Altaf](https://github.com/Altafahmed99)

---

## 🚀 Live Demo

![SmartSupport AI Dashboard](https://img.shields.io/badge/Status-Working-brightgreen)

The project includes a **SaaS-style web dashboard** with:
- 📝 **New Ticket** — Paste any support inquiry for instant AI classification
- 📊 **Analytics** — Real-time priority distribution charts
- 🕓 **History** — Full log of all classified tickets
- ⚙️ **Settings** — API health check & data export

---

## ⚙️ How Tickets Are Categorized

1. **Text Preprocessing** — Ticket text is cleaned (lowercased, punctuation removed, stop words filtered) using NLTK.
2. **TF-IDF Vectorization** — Cleaned text is converted into numerical features using Term Frequency–Inverse Document Frequency.
3. **Logistic Regression** — A trained classifier predicts the ticket category (e.g., Hardware, HR Support, Access, Purchase, etc.).
4. **Priority Tagging** — A rule-based engine scans for urgency keywords:
   - 🔴 **High** → `crash`, `urgent`, `down`, `blocked`
   - 🟡 **Medium** → `cancel`, `slow`, `refund`, `failed`
   - 🟢 **Low** → Everything else

---

## 📊 Model Performance

| Metric | Score |
|--------|-------|
| **Overall Accuracy** | 85% |
| **Best Category (Purchase)** | 97% Precision |
| **Macro Avg F1** | 0.85 |

Evaluated on 9,568 test tickets across 8 categories.

---

## 🛠️ Project Structure

```
ticket_classification/
├── dataset/                # CSV data files (not tracked by git — see Setup)
├── models/                 # Exported ML models (.pkl — generated via script)
├── notebooks/
│   ├── 01_data_exploration_and_preprocessing.ipynb
│   ├── 02_model_training_and_evaluation.ipynb
│   └── 03_priority_logic.ipynb
├── src/
│   ├── app.py              # FastAPI backend server
│   └── export_model.py     # Script to train & export models
├── index.html              # SaaS web dashboard (Tailwind CSS)
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 📦 Setup & Installation (For Reviewers)

### Prerequisites
- Python 3.8 or higher

### Quick Start (3 commands!)
```bash
# 1. Clone the repo
git clone https://github.com/Altafahmed99/FUTURE_ML_02.git
cd FUTURE_ML_02

# 2. Install dependencies
pip install -r requirements.txt

# 3. Launch the web app
uvicorn src.app:app --reload
```
Then open **http://127.0.0.1:8000** in your browser 🎉

> ✅ The pre-trained model files (`models/model.pkl` and `models/vectorizer.pkl`) are already included in the repo. No dataset download or retraining needed!

### (Optional) Retrain the Model
If you want to retrain from scratch:
1. Place your dataset CSV in the `dataset/` folder
2. Run the Jupyter notebooks in order (01 → 02 → 03)
3. Run `python src/export_model.py` to regenerate the `.pkl` files

---

## 🧠 Skills Demonstrated
- Text preprocessing & NLP (NLTK)
- Feature extraction (TF-IDF)
- ML classification (Logistic Regression, Scikit-learn)
- Rule-based priority logic
- Model evaluation (Accuracy, Precision, Recall, Confusion Matrix)
- Full-stack web development (FastAPI + Tailwind CSS)

---

## 📄 License
This project is for educational purposes as part of the FutureInterns Machine Learning internship program.
