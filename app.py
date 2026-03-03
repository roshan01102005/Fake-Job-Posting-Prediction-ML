import os
import pickle

from flask import Flask, request, render_template
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences

# ----------------- ENV SETTINGS -----------------
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"

app = Flask(__name__)

# ----------------- LOAD TOKENIZER -----------------
with open("tokenizer.pkl", "rb") as f:
    tokenizer = pickle.load(f)

# ----------------- LOAD MODEL -----------------
model = load_model("fake_job_lstm_model.h5")

MAX_SEQUENCE_LENGTH = 200

# ----------------- TEXT PREPROCESSING -----------------
def preprocess_text(text):
    seq = tokenizer.texts_to_sequences([text])
    return pad_sequences(seq, maxlen=MAX_SEQUENCE_LENGTH)

# ----------------- RULE-BASED FRAUD INDICATORS -----------------
def find_fraud_reasons(text):
    text = text.lower()
    reasons = []

    if "no experience" in text or "fresher" in text:
        reasons.append("No experience required (common scam indicator)")

    if "work from home" in text or "remote" in text:
        reasons.append("Work-from-home promise (frequent scam pattern)")

    if any(w in text for w in ["instant", "immediate", "urgent"]):
        reasons.append("Urgency pressure used")

    if any(w in text for w in ["fee", "deposit", "registration", "payment", "refundable"]):
        reasons.append("Requests money or registration fee")

    if any(w in text for w in ["whatsapp", "telegram"]):
        reasons.append("Uses informal hiring channels")

    if "earn" in text and any(w in text for w in ["daily", "weekly", "fast", "easily"]):
        reasons.append("Unrealistic earning claims")

    if any(w in text for w in ["no interview", "direct joining", "offer immediately"]):
        reasons.append("Job offered without interview")

    if any(w in text for w in ["limited slots", "only few seats"]):
        reasons.append("Artificial scarcity pressure")

    return reasons

# ----------------- ROUTES -----------------
@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    combined_text = request.form.get("combined_text")

    if not combined_text:
        return render_template(
            "index.html",
            prediction="Please enter the job description."
        )

    # ---------- ML Prediction ----------
    input_data = preprocess_text(combined_text)
    prob = float(model.predict(input_data)[0][0])  # ensure float

    # ---------- Convert to 1–100 Risk Score ----------
    fraud_score = int(round(prob * 99)) + 1   # range 1–100 guaranteed
    fraud_score = max(1, min(fraud_score, 100))

    # ---------- Rule-Based Analysis ----------
    rule_reasons = find_fraud_reasons(combined_text)
    rule_count = len(rule_reasons)

    # ---------- Accuracy Boost (Rule Weighting) ----------
    # Each strong fraud rule increases confidence slightly
    fraud_score += rule_count * 4
    fraud_score = min(fraud_score, 100)

    legit_score = 101 - fraud_score

    # ---------- FINAL DECISION LOGIC ----------
    if fraud_score >= 85 and rule_count >= 2:
        result_text = f"This Is Fraudulent (risk score: {fraud_score}/100)"
        reasons = rule_reasons

    elif 60 <= fraud_score < 85:
        result_text = f"This Is Suspicious (risk score: {fraud_score}/100 – manual review recommended)"
        reasons = rule_reasons

    else:
        result_text = f"This Is Legitimate (Hope score: {fraud_score}/100)"
        reasons = []

    return render_template(
        "index.html",
        prediction=result_text,
        reasons=reasons
    )

# ----------------- RUN APP -----------------
if __name__ == "__main__":
    app.run(debug=True)