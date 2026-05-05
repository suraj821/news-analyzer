import redis
import json
from transformers import pipeline

# Load the BERT pipeline for sentiment or fake news classification
# Note: This will download ~500MB on first start
classifier = pipeline("text-classification", model="mrm8488/bert-tiny-finetuned-fake-news-detection")

r = redis.Redis(host='redis-service', port=6379, db=0)

def analyze():
    print("BERT Model Loaded. Ready...")
    while True:
        _, message = r.blpop("news_queue")
        data = json.loads(message)
        
        # BERT Inference
        result = classifier(data['summary'])[0]
        
        label = result['label']
        score = result['score']
        
        print(f"ANALYSIS: [{label}] Confidence: {score:.2f} | Title: {data['title'][:50]}...")

if __name__ == "__main__":
    analyze()