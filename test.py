from transformers import pipeline

# Sentiment analysis using a pretrained model
classifier = pipeline("sentiment-analysis")
result = classifier("I love Hugging Face!")
print(result)