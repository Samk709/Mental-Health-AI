import torch
from transformers import BertForSequenceClassification, BertTokenizer
import streamlit as st

@st.cache_resource
def load_model():
    model = BertForSequenceClassification.from_pretrained("results")
    tokenizer = BertTokenizer.from_pretrained("results")
    model.eval()
    return model, tokenizer

model, tokenizer = load_model()

def predict_risk(text):
    inputs = tokenizer(text, return_tensors="pt", truncation=True, padding=True)
    with torch.no_grad():
        outputs = model(**inputs)
        pred = torch.argmax(outputs.logits, dim=1).item()

    if pred == 1:
        return 80
    return 20
