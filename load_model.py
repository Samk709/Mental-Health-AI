import os
from transformers import BertForSequenceClassification, BertTokenizer
import torch

# -----------------------------
# 1️⃣ Set model path
# -----------------------------
model_path = "./results"  # Change to "./final_model" if your folder is different

# -----------------------------
# 2️⃣ Check if the folder exists and has pytorch_model.bin
# -----------------------------
if os.path.exists(model_path) and "pytorch_model.bin" in os.listdir(model_path):
    try:
        # Load model
        model = BertForSequenceClassification.from_pretrained(model_path)
        tokenizer = BertTokenizer.from_pretrained(model_path)
        print("✅ Model and tokenizer loaded successfully from:", model_path)
    except Exception as e:
        print("❌ Error loading model:", e)
        model = None
        tokenizer = None
else:
    print("❌ No trained model found in the folder:", model_path)
    print("ℹ️ Please train the model first or check the path.")
    model = None
    tokenizer = None

# -----------------------------
# 3️⃣ Example: test model on a sample text (optional)
# -----------------------------
if model and tokenizer:
    sample_text = "I feel happy today!"
    inputs = tokenizer(sample_text, return_tensors="pt", padding=True, truncation=True, max_length=128)
    
    with torch.no_grad():
        outputs = model(**inputs)
        logits = outputs.logits
        predicted_class = torch.argmax(logits, dim=1).item()
    
    print(f"Sample text: '{sample_text}'")
    print(f"Predicted class index: {predicted_class}")
