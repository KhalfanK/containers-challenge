# Coderco Containers Challenge: My Solution
 
All the files in this `solution_flask` folder were created to meet the objectives of the challenge to build a multi-container application, set by CoderCo.
 
This README file contains proof of my deployment of the app, as well as an explanation of my solution.
 
## Deployment Proof
 
**Terminal Command:**
 
![Docker-compose Up Image](../Assets/2026-05-04-16-33-46.png)
 
**'/' route:**
 
!['/' route proof](../Assets/2026-05-04-16-35-37.png)
 
**'/count' route:**
 
!['/count' route proof](../Assets/2026-05-04-16-36-06.png)
 
 
# Explanation

This app consists of a Flask web server and a Redis database running as two separate containers on a shared Docker network. Below are the step we took to make and deploy the app.
 
## 1. Creating Flask App
 
 
Once I made my `solution_flask` folder the first step was to create the `app.py` file which would contain the code for my **Flask** app.
 
I imported the libraries that we will be using. **Flask** is used to develop the application logic and routing, while **redis** in our case is used as the database to store how many times we refresh the webpage.
 
```
from flask import Flask
import redis
```
 
I then made an `app` variable and assigned it `Flask(__name__)`. This means we have created a new object `app` which inherits from the class `Flask`, meaning it gets all the attributes and methods built into that class.
 
```
app = Flask(__name__)
```
 
The next line is used to establish a connection to a Redis database.
 
```
redis_client = redis.Redis(host='redis', port=6379, db=0)
```
 
I named the variable `redis_client` and used the `redis.Redis()` function to create a class instance which configures our client. It holds the connection settings for when a TCP request is made. We set the hostname of the container to `redis`, the port to `6379`, and `db=0` sets the behaviour of the Redis database to use the default one.
 
`@app.route` is a Flask decorator that defines what happens when someone navigates to the `/` and `/count` routes. The function below each decorator is called by Flask when that route is requested, and its return value is sent back to the browser.
 
```
@app.route('/')
def welcome():
    return "Welcome to Flask!  Navigate to /count to see the visit count increment each time you refresh the page."
```
 
When someone requests the `/` route, the `welcome()` function is called which greets the user and gives them more information about the `/count` route.
 
```
@app.route('/count')
def count():
    count = redis_client.incr('visit_count')
    return f"This page has been visited {count} times."
```
 
When someone requests the `/count` route, the `count()` function is called. `redis_client.incr` is a Redis class instance method which increases the value of the number stored in the database under the key `visit_count` by 1. This means whenever the browser is refreshed the count increases, and is reflected with a message that can be read by the user.
 
`incr` is also clever in that if the key `visit_count` does not exist yet in Redis, it automatically creates it and sets it to `1` rather than throwing an error. So the very first time someone hits `/count` it creates the key and returns `1`.
 
For example if you navigate to the route and refresh 9 times the message displayed would be:
 
> This page has been visited 10 times.
 
The last lines run the app on port 5000.
 
```
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
```
 
This block starts the Flask development server, but only if the script is run directly. This is the meaning of `if __name__ == '__main__':`.
 
`host='0.0.0.0'` tells Flask to listen on all network interfaces, making it reachable from outside the container.
 
`port=5000` is the port it listens on, which we later map to port 5000 on the host machine via the `-p 5000:5000` flag in Docker, allowing the browser to reach it at `localhost:5000`.
 
## 2. Writing the Dockerfile
 
```
FROM python:3.9-slim
```
 
This downloads the official `python:3.9-slim` image from Docker Hub, so we have Python available in our container.
 
```
WORKDIR /app
```
 
Changes the working directory of the container. Following commands will work in or relative to this path. This command will also create the path if it does not already exist.
 
```
COPY requirements.txt .
```
 
I made a text file in the same folder as the Dockerfile. This is where you can list dependencies for your container, in our case `flask` and `redis`. The `COPY` command copies `requirements.txt` from the host system to the current working directory of our container.
 
```
RUN pip install --no-cache-dir -r requirements.txt
```
 
The `RUN` command tells Docker to execute the following statement. `pip install` is used to download dependencies. By default pip caches downloaded files; to disable this behaviour we use the `--no-cache-dir` flag. The `-r` flag tells pip to read dependencies from a specified text file, and `requirements.txt` is the file that contains the names of the dependencies, and can also include specific versions.
 
```
COPY . .
```
 
This copies all files in the directory where our Dockerfile lives on the host system into the current working directory in our container.
 
```
EXPOSE 5000
```
 
This tells Docker that our container listens on port 5000.
 
```
CMD ["python","app.py"]
```
 
This command sets the default interpreter, `python` in this case, and passes `app.py` to it as an argument.
 
## 3. Building the Image and Deploying Containers
 
The `Dockerfile`, `app.py`, and `requirements.txt` have been created, which means we have everything needed to run our containers.
 
```
docker build -t solution_flask .
```
 
This tells the Docker daemon to build an image called `solution_flask` using the Dockerfile found in the host's current working directory (denoted by `.`). The `-t` flag is used to tag the image; by default it will be tagged as `latest`. In the end we get an image called `solution_flask:latest` that has all the files and dependencies we need.
 
```
docker network create my-app-network
```
 
We will have two containers: one for our development server (Flask) and one for the database (Redis). Since these containers are isolated they cannot communicate with each other by default. This is why we use `docker network create` to create a network called `my-app-network` that acts as a logical bridge between the two isolated containers.
 
```
docker run -d --name redis --network my-app-network redis:alpine
```
 
This runs our database container in detached mode, specified by the `-d` flag, which makes it run in the background and stops our terminal from getting locked. The container is named `redis` to match the hostname used in our Flask app, and we set its network to `my-app-network`. The `redis:alpine` at the end is the image from Docker Hub that the container will be based on.
 
```
docker run -d --name solution --network my-app-network -p 5000:5000 solution_flask
```
 
This line runs our Flask development server, which we named `solution`. We give it the same network as our database `my-app-network` so they can communicate. The `-p 5000:5000` maps port 5000 on the host machine to port 5000 on the container, and the container is based on the image we built at the start of this section, `solution_flask`.
 
Our containers are now up and running. When we use our browser to connect to `http://localhost:5000/` and `http://localhost:5000/count` we can see our app running.
 
```
docker stop redis solution
```
 
This line is used to stop our containers. Since we named them `redis` and `solution` we can stop them by name. Alternatively we can use `docker ps` to get their container IDs and use those in the `docker stop` command instead.
 
## 4. Docker Compose
 
In modern development, running containers and getting them to communicate with each other can be done in one step using Docker Compose.
 
```yaml
services:
  web:
    build: .
    ports:
      - "5000:5000"
    depends_on:
      - redis
 
  redis:
    image: redis:alpine
```
 
This `docker-compose.yml` file defines a multi-container application that links the web service to a Redis cache. The web service builds the local application and exposes port 5000, while the redis service pulls a lightweight pre-built Redis image. Docker Compose automatically attaches both containers to a shared default network, allowing the web application to communicate with the Redis service by name.
 
We can then use `docker compose up -d` to start running our services while keeping the terminal free, and `docker compose down` to stop them.













