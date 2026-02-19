from transformers import pipeline

emotion_classifier = pipeline("text-classification", model="bhadresh-savani/distilbert-base-uncased-emotion")

text = "I feel hopeless today"
emotion = emotion_classifier(text)
print(emotion)
