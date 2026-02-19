from transformers import BertTokenizer, BertForSequenceClassification, pipeline
import torch

# -------------------------
# 1️⃣ Load Trained Severity Model
# -------------------------
tokenizer = BertTokenizer.from_pretrained("./results")
model = BertForSequenceClassification.from_pretrained("./results")

# -------------------------
# 2️⃣ Load Emotion Pipeline
# -------------------------
emotion_classifier = pipeline(
    "text-classification",
    model="bhadresh-savani/distilbert-base-uncased-emotion"
)

# -------------------------
# 3️⃣ Input Text
# -------------------------
text = "I feel very hopeless and sad today"

# -------------------------
# 4️⃣ Predict Severity
# -------------------------
inputs = tokenizer(text, return_tensors="pt", truncation=True)
with torch.no_grad():
    outputs = model(**inputs)
probs = torch.softmax(outputs.logits, dim=1)
severity = torch.argmax(probs, dim=1).item()
severity_prob = probs[0][severity].item()

# -------------------------
# 5️⃣ Predict Emotion
# -------------------------
emotion = emotion_classifier(text)[0]
negative_emotions = ["sadness", "anger", "fear", "disgust"]
negative_emotion_score = emotion['score'] if emotion['label'].lower() in negative_emotions else 0.0

# -------------------------
# 6️⃣ Suicidal Keywords Score
# -------------------------
suicidal_keywords = ["suicide", "kill myself", "hopeless", "end it"]
suicidal_keywords_score = 1.0 if any(word in text.lower() for word in suicidal_keywords) else 0.0

# -------------------------
# 7️⃣ Risk Score Calculation
# -------------------------
risk_score = (severity_prob*0.5) + (negative_emotion_score*0.3) + (suicidal_keywords_score*0.2)

# -------------------------
# 8️⃣ Map Risk Level
# -------------------------
if risk_score < 0.4:
    level = "Low Risk"
elif risk_score < 0.7:
    level = "Medium Risk"
else:
    level = "High Risk"

# -------------------------
# 9️⃣ Output
# -------------------------
print(f"Text: {text}")
print(f"Severity: {severity} (prob {severity_prob:.2f})")
print(f"Emotion: {emotion['label']} (score {emotion['score']:.2f})")
print(f"Risk Score: {risk_score:.2f} → {level}")
