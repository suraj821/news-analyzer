import redis
import time
import random
import os

r = redis.Redis(host=os.getenv('REDIS_HOST', 'localhost'), port=6379, db=0)
messages = ["This is a true story", "This is fake news", "Everything is fine", "Total fake report"]

def connect_with_retry():
    while True:
        try:
            r.ping()
            print("Successfully connected to Redis")
            break
        except redis.ConnectionError:
            print("Redis not ready, retrying in 2 seconds...")
            time.sleep(2)

def produce_news():
    while True:
        msg = random.choice(messages)
        r.rpush("news_queue", msg)
        # Fast production to build pressure
        time.sleep(0.01) 

if __name__ == "__main__":
    connect_with_retry()
    print("Producer started...")
    produce_news()