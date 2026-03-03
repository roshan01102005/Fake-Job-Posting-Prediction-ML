# 🛡️ Job Poster Defender – Fake Job Posting Detection

An AI-powered web application that detects **fraudulent job postings** using a deep learning LSTM model combined with rule-based fraud indicators. Built with Flask and TensorFlow.

---

## 📌 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Installation & Setup](#installation--setup)
- [How to Run](#how-to-run)
- [How It Works](#how-it-works)
- [Risk Score Levels](#risk-score-levels)
- [Example Inputs](#example-inputs)
  - [🔴 Fraudulent Examples](#-fraudulent-examples)
  - [🟡 Suspicious Examples](#-suspicious-examples)
  - [🟢 Legitimate Examples](#-legitimate-examples)
- [Screenshots](#screenshots)

---

## Overview

Online job scams are a growing problem, targeting job seekers with fake offers to steal money or personal information. **Job Poster Defender** analyzes any job description and returns a **fraud risk score from 1 to 100**, helping users identify scams before they fall victim.

---

## Features

- 🤖 **LSTM Deep Learning Model** trained on real-world fake job posting data
- 🧠 **Rule-Based Fraud Indicator Engine** for explainable AI results
- 📊 **Risk Score (1–100)** with clear verdict: Fraudulent / Suspicious / Legitimate
- 💡 **Reason Breakdown** explaining why a job was flagged
- 🎨 **Modern Dark UI** with futuristic design and smooth animations
- ⚡ **Real-time Analysis** within seconds

---

## Tech Stack

| Layer       | Technology                        |
|-------------|-----------------------------------|
| Backend     | Python, Flask                     |
| ML Model    | TensorFlow / Keras (LSTM)         |
| NLP         | Keras Tokenizer, Pad Sequences    |
| Frontend    | HTML5, CSS3, JavaScript           |
| Deployment  | Flask Dev Server / Gunicorn       |

---

## Project Structure

```
Fake-Job-Posting-Prediction-main/
│
├── app.py                        # Flask app & prediction logic
├── fake_job_lstm_model.h5        # Trained LSTM model
├── fake_job_lstm_model.tflite    # Lightweight TFLite version
├── tokenizer.pkl                 # Fitted Keras tokenizer
├── converting_model.py           # Script to convert h5 → tflite
├── requirements.txt              # Python dependencies
│
├── templates/
│   └── index.html                # Frontend HTML template
│
├── static/
│   └── style.css                 # App styling
│
├── EDA_FAKE_JOB.ipynb            # Exploratory Data Analysis notebook
├── Model_Training.ipynb          # Model training notebook
└── assets/                       # UI assets / screenshots
```

---

## Installation & Setup

### Prerequisites
- Python 3.8 or above
- pip

### Step 1: Clone the Repository
```bash
git clone https://github.com/roshanofficial001-jpg/Fake-Job-Posting-Detection.git
cd Fake-Job-Posting-Detection
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

**requirements.txt includes:**
```
Flask
tensorflow
scikit-learn
numpy
pandas
gunicorn
```

---

## How to Run

```bash
python app.py
```

Then open your browser and visit:

```
http://127.0.0.1:5000
```

---

## How It Works

1. **User pastes** a job description into the text area.
2. The text is **tokenized and padded** to a fixed length of 200 tokens.
3. The **LSTM model** predicts a fraud probability (0.0 → 1.0).
4. The probability is **scaled to a 1–100 risk score**.
5. The **Rule-Based Engine** scans for known fraud patterns and boosts the score accordingly.
6. A **Final Verdict** is returned with specific reasons.

### Rule-Based Fraud Patterns Detected:
| Pattern | Reason |
|---|---|
| "no experience", "fresher" | Common scam indicator |
| "work from home", "remote" | Frequent scam pattern |
| "urgent", "immediate", "instant" | Urgency pressure |
| "fee", "deposit", "payment", "registration" | Requests money |
| "WhatsApp", "Telegram" | Informal hiring channels |
| "earn daily/weekly/fast" | Unrealistic earning claims |
| "no interview", "direct joining" | Job without interview |
| "limited slots", "only few seats" | Artificial scarcity |

---

## Risk Score Levels

| Score Range | Verdict | Meaning |
|---|---|---|
| 85–100 (+ 2 rules triggered) | 🔴 **Fraudulent** | High confidence scam |
| 60–84 | 🟡 **Suspicious** | Needs manual review |
| 1–59 | 🟢 **Legitimate** | Likely a real job |

---

## Example Inputs

Use these sample texts to test the model directly in the app.

---

### 🔴 Fraudulent Examples

> **Paste these into the app to see a FRAUDULENT result.**

---

**Example 1 – Data Entry Scam**
```
Urgent Hiring! Earn ₹5000 daily from home doing simple data entry work.
No experience required. No interview. Direct joining today!
Pay a one-time registration fee of ₹500 to receive your work kit.
Contact us immediately on WhatsApp: +91-XXXXXXXXXX.
Limited slots available – only 10 seats left!
```

---

**Example 2 – Online Reselling Scam**
```
Work from home and earn up to ₹20,000 per week by reselling products online.
Freshers welcome, no qualification needed. Immediate joining, no interview required.
Deposit ₹1000 refundable security amount to get started.
Message us on Telegram for more details. Offer valid for today only!
```

---

**Example 3 – Survey Filling Scam**
```
Earn money fast by filling online surveys from your mobile phone!
No experience needed, freshers and housewives can apply.
Instant daily payout. Pay ₹299 registration fee to access the survey portal.
WhatsApp us now – urgent requirement, only few seats remaining.
Direct joining, no interview needed!
```

---

**Example 4 – Fake BPO Scam**
```
BPO job available – work from home, earn ₹800 per hour.
No experience, no interview, direct joining.
We need people urgently. Send ₹200 as a processing fee via UPI.
Contact on WhatsApp immediately. Limited openings – act now!
Earn fast, work easily from anywhere in India.
```

---

**Example 5 – Fake Part-Time Job**
```
Part-time job opportunity! Earn ₹3000 daily by watching YouTube videos
and completing small tasks on your mobile. No experience required.
Freshers and students welcome. Immediate joining, no interview.
Pay a refundable deposit of ₹750 to activate your account.
Contact via WhatsApp. Only few slots left, apply instantly!
```

---

### 🟡 Suspicious Examples

> **Paste these into the app to see a SUSPICIOUS result.**

---

**Example 1 – Vague Remote Role**
```
We are looking for a remote digital marketing executive.
No prior experience needed – training will be provided.
Work from home and earn up to ₹40,000 per month.
Send your resume on WhatsApp to get shortlisted.
Candidates will be contacted within 24 hours.
```

---

**Example 2 – Informal IT Role**
```
Hiring web developers for a startup. Work from home allowed.
Freshers can apply. Salary: ₹15,000–₹25,000 per month.
No formal interview – just a quick portfolio review on a video call.
Telegram: @techstartup_hire. Immediate requirement.
```

---

**Example 3 – Ambiguous Telecaller Post**
```
Telecaller required for an insurance company.
Work from home option available. Freshers are encouraged to apply.
Earn incentives on every successful call. Urgent requirement.
No experience necessary – full training will be provided.
Call or WhatsApp us for details.
```

---

**Example 4 – Suspicious Sales Job**
```
Field sales executive needed for FMCG company.
Work in your area – flexible timings, work from home also possible.
Earn weekly incentives. Immediate joining for selected candidates.
Basic qualification required. Contact us urgently as positions are limited.
WhatsApp your CV to apply.
```

---

**Example 5 – Vague Content Writing Role**
```
Content writers needed for a media company. Work from home.
No experience required – freshers preferred. Earn ₹12,000–₹20,000/month.
Flexible hours. Urgent openings. Apply today.
Contact recruiter on WhatsApp for interview scheduling.
```

---

### 🟢 Legitimate Examples

> **Paste these into the app to see a LEGITIMATE result.**

---

**Example 1 – Software Engineer Role**
```
We are hiring a Software Engineer (3+ years experience) at Infosys, Bangalore.
Role: Backend development using Java Spring Boot and microservices architecture.
Compensation: ₹12–18 LPA based on experience.
Interview process: 2 technical rounds + 1 HR round conducted on-site.
Apply through our official careers portal at careers.infosys.com.
```

---

**Example 2 – Data Analyst Position**
```
TCS is looking for a Data Analyst with 2–4 years of experience in SQL, Python,
and Tableau. Role based in Chennai, hybrid work model (3 days office).
Responsibilities: Dashboard creation, report generation, and business insights.
Compensation: ₹7–10 LPA. Formal interview process with written test and panel discussion.
Apply at tcs.com/careers with your updated resume.
```

---

**Example 3 – HR Executive Opening**
```
Wipro is hiring an HR Executive for its Hyderabad office.
Required: MBA in HR with 1–2 years of experience in recruitment and onboarding.
Salary: ₹4–6 LPA. Fixed office hours (9 AM – 6 PM, Mon–Fri).
Selection process includes telephonic screening, aptitude test, and face-to-face HR interview.
Apply via LinkedIn or email at hr.careers@wipro.com.
```

---

**Example 4 – UX Designer Role**
```
Zoho Corporation is hiring a UI/UX Designer for its product design team in Chennai.
Minimum 2 years of experience with Figma, Adobe XD, and user research.
Salary: ₹8–14 LPA. Full-time, on-site role at Zoho's SIPCOT campus.
Interview: Portfolio review, design task, and panel interviews.
Apply at careers.zoho.com. Only shortlisted candidates will be contacted.
```

---

**Example 5 – Accountant Job**
```
A reputed manufacturing company in Coimbatore is hiring an Accountant.
Requirements: B.Com / M.Com with 3+ years of experience in Tally ERP, GST filing, and payroll.
CTC: ₹3.5–5 LPA. Monday to Saturday, 9 AM to 6 PM.
Walk-in interviews every Saturday between 10 AM – 1 PM at our factory office.
Bring original documents and updated resume. Contact: hr@companyname.com.
```

---

## Screenshots

> Run the app at `http://127.0.0.1:5000` and paste the examples above to test predictions.

---

## 📄 License

This project is for educational and research purposes.

---

## 👨‍💻 Author

Developed as a Final Year AI/ML Project.


________________________________________

 cd Fake-Job-Posting-Prediction-main

 dir


python app.py