# Coderco Containers Challenge

This repository contains my solution for building a multi-container application, set by CoderCo.

## Objective

Create a multi-container application that consists of a simple Python Flask web application and a Redis database. The Flask application should use Redis to store and retrieve data.

## Requirements

1. **Flask Web Application:**:
    - A Flask app that has two routes:
        - `/`: Displays a welcome message.
        - `/count`: Increments and displays a visit count stored in Redis.

2. **Redis Database**:
    - Use Redis as a key-value store to keep track of the visit count.


3. **Dockerize Both Services**:
    - Create Dockerfiles for both the Flask app and Redis.
    - Use Docker Compose to manage the multi-container application.

## Contents

The table below includes links to the content in the folder `solution flask`. Where all files related to the solution of this challenge are.

|Link|Description|
|----|------------|
|[README](solution_flask/)| Notes on my solution for this challenge|
|[app.py](solution_flask/app.py)| Contains all the code for logic of the application|
|[Dockerfile](solution_flask/Dockerfile)| Instructions for Docker to build image|
|[docker-compose.yml](solution_flask/docker-compose.yml)| .yml file for configuring containers and networks|
|[requirements.txt](solution_flask/requirements.txt)| .txt file with dependencies|

## Reflections

This challenge was a big insight into Docker, helping me get familiar with the concept of containerisation and how it is used in practice. The most challenging part of this challenging part of this was writing and understanding what I was doing in the Dockerfile, being aware of what Docker is doing under the hood, for example layer caching meaning I have to be intentional with the order of my commands to avoid a heavy image. This project was useful in solidifying how containers are isolated and networks are needed to bridge this isolation and get the containers to communicate.

One thing this clarifies for me is why a tool like kubernetes is needed, as of now I haven't started my learning on kubernetes but I can see why a tool like this is needed, to ochestrate these containers in massive numbers. I think a handful of containers can be managed by a user on one machine but to scale is processes need to be handled automatically.


