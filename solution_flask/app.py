from flask import Flask
import redis


app = Flask(__name__)
redis_client = redis.Redis(host='redis', port=6379, db=0)

@app.route('/')
def welcome():
    return "Welcome to Flask!  Navigate to /count to see the visit count increment each time you refresh the page."


@app.route('/count')
def count():
    count = redis_client.incr('visit_count')
    return f"This page has been visited {count} times."

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)