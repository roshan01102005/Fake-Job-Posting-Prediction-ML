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
def find_fraud_indicators(text):
    text_lower = text.lower()
    reasons = []

    if "no experience" in text_lower or "fresher" in text_lower:
        reasons.append("No experience required (common scam indicator)")

    if "work from home" in text_lower or "wfh" in text_lower:
        reasons.append("Work-from-home promise (frequent scam pattern)")

    if any(w in text_lower for w in ["instant", "immediate hiring", "urgent hiring", "urgently required"]):
        reasons.append("Urgency pressure used")

    if any(w in text_lower for w in ["registration fee", "security deposit", "refundable deposit", "pay to join"]):
        reasons.append("Requests money or registration fee")

    if any(w in text_lower for w in ["whatsapp", "telegram"]):
        reasons.append("Uses informal hiring channels (WhatsApp/Telegram)")

    if "earn" in text_lower and any(w in text_lower for w in ["daily", "weekly", "fast", "easily", "घर बैठे"]):
        reasons.append("Unrealistic earning claims")

    if any(w in text_lower for w in ["no interview", "direct joining", "offer immediately", "joining immediately"]):
        reasons.append("Job offered without proper interview")

    if any(w in text_lower for w in ["limited slots", "only few seats", "hurry", "last few openings"]):
        reasons.append("Artificial scarcity pressure")

    if any(w in text_lower for w in ["part time", "part-time"]) and any(
        w in text_lower for w in ["earn", "income", "money", "cash"]
    ):
        reasons.append("Part-time high-pay claim (common scam pattern)")

    return reasons


# ----------------- LEGITIMATE SIGNALS (reduce false positives) -----------------
def count_legit_signals(text):
    text_lower = text.lower()
    count = 0

    # Formal education requirements
    if any(w in text_lower for w in ["bachelor", "master", "degree", "b.e", "b.tech", "mba", "phd", "diploma"]):
        count += 1

    # Mentions of a real hiring process
    if any(w in text_lower for w in ["interview", "selection process", "shortlisted", "screening"]):
        count += 1

    # Specific experience requirements
    if any(w in text_lower for w in ["years of experience", "yrs experience", "2+ years", "3+ years", "5+ years"]):
        count += 1

    # Official application channels
    if any(w in text_lower for w in ["official", "careers page", "apply online", "linkedin", "naukri", "indeed", "company website"]):
        count += 1

    # Clear salary / compensation info
    if any(w in text_lower for w in ["salary", "lpa", "ctc", "per annum", "compensation package", "stipend"]):
        count += 1

    # Formal job description language
    if any(w in text_lower for w in ["responsibilities", "requirements", "qualifications", "skills required", "job description"]):
        count += 1

    # Named, established companies
    if any(w in text_lower for w in ["infosys", "tcs", "wipro", "accenture", "cognizant", "google", "microsoft",
                                      "amazon", "goldman sachs", "deloitte", "ibm", "hcl", "tech mahindra"]):
        count += 2   # Strong legit signal

    return count


# ----------------- ROUTES -----------------
@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    combined_text = request.form.get("combined_text", "").strip()

    if not combined_text:
        return render_template("index.html", prediction="Please enter the job description.")

    # ── Step 1: Rule-Based Scoring (PRIMARY CLASSIFIER) ────────────────────
    rule_reasons = find_fraud_indicators(combined_text)
    rule_count   = len(rule_reasons)
    legit_count  = count_legit_signals(combined_text)

    # Each fraud rule   → +15 risk points
    # Each legit signal → -10 risk points
    # Neutral baseline  = 20 (gives legit jobs room to score low)
    rule_score = 20 + (rule_count * 15) - (legit_count * 10)
    rule_score = max(0, min(100, rule_score))

    # ── Step 2: ML Model (SECONDARY – tiny tiebreaker only) ────────────────
    # The LSTM is over-confident and outputs near-1.0 for most text,
    # so we limit its contribution to a small ±10 nudge.
    input_data = preprocess_text(combined_text)
    raw_prob   = float(model.predict(input_data)[0][0])
    ml_nudge   = int((raw_prob - 0.5) * 20)   # maps 0→-10, 0.5→0, 1→+10

    # ── Step 3: Final Combined Score ────────────────────────────────────────
    fraud_score = rule_score + ml_nudge
    fraud_score = max(1, min(100, fraud_score))
    legit_score = 101 - fraud_score

    # ── Step 4: Decision Thresholds ─────────────────────────────────────────
    if fraud_score >= 60:
        result_text = f"This Is Fraudulent (risk score: {fraud_score}/100)"
        reasons = rule_reasons

    elif 35 <= fraud_score < 60:
        result_text = f"This Is Suspicious (risk score: {fraud_score}/100 – manual review recommended)"
        reasons = rule_reasons

    else:
        result_text = f"This Is Legitimate (safety score: {legit_score}/100)"
        reasons = []

    return render_template(
        "index.html",
        prediction=result_text,
        reasons=reasons,
        combined_text=combined_text
    )


# ----------------- RUN APP -----------------
if __name__ == "__main__":
    app.run(debug=True)