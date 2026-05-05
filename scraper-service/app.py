import redis
import time
import json
from feedparser import parse # pip install feedparser

r = redis.Redis(host='redis-service', port=6379, db=0)

def fetch_real_news():
    # Example: Pulling from a public RSS news feed
    feed = parse("https://rss.nytimes.com/services/xml/rss/nyt/World.xml")
    for entry in feed.entries:
        data = {
            "title": entry.title,
            "summary": entry.summary,
            "source": "NYT"
        }
        r.rpush("news_queue", json.dumps(data))
        print(f"Pushed: {entry.title}")
        time.sleep(2) # Don't overwhelm the queue

if __name__ == "__main__":
    fetch_real_news()