
from flask import Flask
import redis
import os

app = Flask(__name__)

# Connect to Redis using the Docker Compose service name
redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=6379,
    decode_responses=True
)


@app.route("/")
def home():
    return "Welcome to my Docker Flask application!"


@app.route("/count")
def count():
    visits = redis_client.incr("visits")
    return f"This page has been visited {visits} times!"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
