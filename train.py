# train.py
import os
import torch
from transformers import BertForSequenceClassification, BertTokenizer, Trainer, TrainingArguments
from datasets import Dataset
from sklearn.metrics import accuracy_score, precision_recall_fscore_support

# ------------------------------
# 1️⃣ Create output folder
# ------------------------------
if not os.path.exists("./results"):
    os.makedirs("./results")

# ------------------------------
# 2️⃣ Tiny example dataset
# ------------------------------
train_texts = ["I feel good", "I am sad", "I am very happy", "I feel terrible"]
train_labels = [0, 1, 0, 1]  # 0 = positive, 1 = negative

test_texts = ["I am happy", "I am upset"]
test_labels = [0, 1]

train_dataset = Dataset.from_dict({"text": train_texts, "labels": train_labels})
test_dataset = Dataset.from_dict({"text": test_texts, "labels": test_labels})

# ------------------------------
# 3️⃣ Load model & tokenizer
# ------------------------------
model_name = "bert-base-uncased"
tokenizer = BertTokenizer.from_pretrained(model_name)
model = BertForSequenceClassification.from_pretrained(model_name, num_labels=2)

# Tokenize function
def tokenize(batch):
    return tokenizer(batch["text"], padding="max_length", truncation=True, max_length=64)

train_dataset = train_dataset.map(tokenize, batched=True)
test_dataset = test_dataset.map(tokenize, batched=True)

# Only keep required columns for PyTorch
train_dataset.set_format("torch", columns=["input_ids", "attention_mask", "labels"])
test_dataset.set_format("torch", columns=["input_ids", "attention_mask", "labels"])

# ------------------------------
# 4️⃣ Metrics function
# ------------------------------
def compute_metrics(pred):
    labels = pred.label_ids
    preds = pred.predictions.argmax(-1)
    acc = accuracy_score(labels, preds)
    precision, recall, f1, _ = precision_recall_fscore_support(labels, preds, average="binary", zero_division=0)
    return {"accuracy": acc, "precision": precision, "recall": recall, "f1": f1}

# ------------------------------
# 5️⃣ Training arguments
# ------------------------------
training_args = TrainingArguments(
    output_dir="./results",
    num_train_epochs=3,
    per_device_train_batch_size=2,
    per_device_eval_batch_size=2,
    warmup_steps=0,
    weight_decay=0.01,
    logging_dir="./logs",
    logging_steps=1,
    evaluation_strategy="steps",
    save_strategy="steps",
    save_steps=2,      # save every 2 steps
    save_total_limit=1,
    load_best_model_at_end=True,
    no_cuda=True       # CPU only
)

# ------------------------------
# 6️⃣ Trainer
# ------------------------------
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=train_dataset,
    eval_dataset=test_dataset,
    compute_metrics=compute_metrics
)

# ------------------------------
# 7️⃣ Train the model
# ------------------------------
trainer.train()

# ------------------------------
# ------------------------------
# 8️⃣ Save final model & tokenizer explicitly
# ------------------------------
output_dir = os.path.join(os.getcwd(), "results")
os.makedirs(output_dir, exist_ok=True)

# Save model
model_path = os.path.join(output_dir, "pytorch_model")
model.save_pretrained(model_path)
print(f"Model saved at: {model_path}")

# Save tokenizer
tokenizer_path = os.path.join(output_dir, "tokenizer")
tokenizer.save_pretrained(tokenizer_path)
print(f"Tokenizer saved at: {tokenizer_path}")
