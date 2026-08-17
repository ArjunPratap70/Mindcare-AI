from flask import Flask, request, jsonify
from flask_cors import CORS
import numpy as np
from sklearn.linear_model import LinearRegression

app = Flask(__name__)
CORS(app)

@app.get("/health")
def health():
    return jsonify({"status": "ok", "service": "MindCare AI Flask API"})

@app.post("/predict-mood")
def predict_mood():
    data = request.get_json(silent=True) or {}
    history = data.get("mood_history", [])

    if not history:
        return jsonify({
            "prediction": "neutral",
            "confidence": 0.50,
            "message": "Add more mood entries for a better trend estimate."
        })

    values = np.asarray(history, dtype=float)
    if len(values) < 2:
        return jsonify({
            "prediction": "neutral",
            "confidence": 0.55,
            "message": "At least two mood values are recommended."
        })

    x = np.arange(len(values)).reshape(-1, 1)
    model = LinearRegression().fit(x, values)
    slope = float(model.coef_[0])

    if slope < -0.25:
        prediction, confidence = "declining", 0.82
    elif slope > 0.25:
        prediction, confidence = "improving", 0.82
    else:
        prediction, confidence = "stable", 0.70

    return jsonify({
        "prediction": prediction,
        "confidence": round(confidence, 2),
        "trend": round(slope, 3)
    })

@app.post("/chat")
def chat():
    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").lower().strip()

    if any(word in message for word in ["suicide", "kill myself", "self harm", "hurt myself"]):
        reply = (
            "I'm sorry you're dealing with something this painful. "
            "Please contact a trusted person and a qualified local emergency or crisis service immediately."
        )
    elif any(word in message for word in ["stress", "stressed", "anxious", "anxiety"]):
        reply = (
            "Try slowing your breathing for a few minutes, take a short break, "
            "and focus on one small task you can control right now."
        )
    elif "sleep" in message:
        reply = (
            "A consistent sleep and wake time can help. Try reducing caffeine late in the day "
            "and putting screens away before bed."
        )
    else:
        reply = (
            "I'm here to listen. Tell me a little more about what has been on your mind."
        )

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
