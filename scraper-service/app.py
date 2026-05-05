import requests
import time

def fetch_real_time_news():
    api_key = ""
    # Query for broad terms like 'technology' or 'business' to maximize volume
    url = f"https://newsapi.org/v2/everything?q=technology&sortBy=publishedAt&apiKey={api_key}"
    
    response = requests.get(url)
    articles = response.json().get('articles', [])
    
    for article in articles:
        # Push the content to Redis/Kafka
        news_payload = {
            "title": article['title'],
            "description": article['description'],
            "url": article['url']
        }
        r.lpush('news_queue', str(news_payload))
        print(f"Produced: {article['title']}")

while True:
    fetch_real_time_news()
    time.sleep(5) # Wait 1 minute for fresh updates