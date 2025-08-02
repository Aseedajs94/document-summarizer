from transformers import pipeline

summarizer = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6")

text = "Artificial Intelligence is changing the world rapidly with advancements in deep learning and natural language processing."

summary = summarizer(text, max_length=50, min_length=10, do_sample=False)
print(summary)
