import torch
from transformers import BertTokenizer, BertForSequenceClassification

model_path = "results"

tokenizer = BertTokenizer.from_pretrained(model_path)
model = BertForSequenceClassification.from_pretrained(model_path)

def predict(text):
    inputs = tokenizer(text, return_tensors="pt", truncation=True, padding=True)
    outputs = model(**inputs)
    prediction = torch.argmax(outputs.logits).item()
    return prediction

# Test examples
texts = [
    "I feel very happy today",
    "I want to end everything",
    "Life is meaningless",
    "I am excited about my future"
]

for text in texts:
    result = predict(text)
    label = "High Risk" if result == 1 else "Low Risk"
    print(f"Text: {text}")
    print(f"Prediction: {label}")
    print("-" * 40)
