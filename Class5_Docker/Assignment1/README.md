FLASK & REDIS - DOCKER MULTI-CONTAINER PROJECT
PROJECT OVERVIEW

This project involves building a simple multi-container application using Docker.

The application consists of a Python Flask web application and a Redis database. Both services run in separate Docker containers and communicate through a shared Docker network.

The Flask application has two routes:

/ Displays a welcome message.
/count Increments and displays a visit counter stored in Redis.

The aim of the exercise was to gain practical experience with Docker, containerisation, networking and Docker Compose.


TECHNOLOGIES USED
Python
Flask
Redis
Docker
Docker Compose
Git and GitHub
MY APPROACH

I decided to separate the application and database into two individual containers.

WEB APPLICATION:

I created a Python Flask application with two routes.

The homepage displays a welcome message, while the /count route connects to Redis and increments a visit counter every time the page is refreshed.

I created a Dockerfile inside the Web directory using an official Python image. This installs the required dependencies, copies the application files and starts the Flask application.

REDIS DATABASE:

I used the official Redis Docker image to provide the database service.

Redis stores the visit counter as a key-value pair, allowing the Flask application to retrieve and update the value.

DOCKER COMPOSE:

I created a docker-compose.yml file in the main Docker directory.

This file builds the Flask application and starts the Redis database alongside it.

Both containers are connected through a shared Docker network, allowing them to communicate with each other.

I also included a Redis health check to ensure the database is ready before the Flask application starts.

HOW TO RUN THE PROJECT
Open a terminal in the main Docker directory.
Build and start the containers:

docker compose up --build

Open a browser and test the following addresses:

Welcome page: http://localhost:5000

Visit counter: http://localhost:5000/count

Refresh the /count page to see the counter increment.
Check the running containers:

docker compose ps

View the container logs:

docker compose logs

Stop the containers:

docker compose down

WHAT I LEARNT

This project helped me develop a better understanding of how Docker works when running multiple services together.

Some of the main things I learnt include:

How to create a Dockerfile and build a custom image.
How to run applications inside Docker containers.
How to use Docker Compose to manage multiple containers.
How to create a shared Docker network.
How containers communicate using service names.
How to connect a Python application to a Redis database.
How to use environment variables to configure containers.
How to use health checks to manage service dependencies.
How to build, start, stop and inspect Docker containers.
CHALLENGES AND HOW I SOLVED THEM

CONNECTING FLASK TO REDIS:

One thing I needed to understand was how the Flask container communicates with Redis.

Initially, it is easy to assume that localhost should be used when connecting to the database. However, each container has its own network environment.

I solved this by using the Redis service name defined in Docker Compose as the hostname. Docker's internal networking allows the Flask container to locate Redis automatically.

CONTAINER STARTUP ORDER:

The Flask application relies on Redis being available when it starts.

To help avoid connection issues, I added a Redis health check and configured Docker Compose to wait until Redis was healthy before starting Flask.

INSTALLING PYTHON DEPENDENCIES:

The Flask application requires additional Python packages to run.

I created a requirements.txt file and configured the Dockerfile to install these packages automatically when the image is built.

This makes the application easier to rebuild and deploy.

FUTURE IMPROVEMENTS

This project provides a good starting point for developing my DevOps skills further.

Some improvements I would like to explore include:

Adding persistent storage for Redis using Docker volumes.
Creating a custom Dockerfile for the Redis database.
Adding automated application testing.
Creating a CI/CD pipeline using GitHub Actions.
Building and publishing Docker images to Docker Hub.
Deploying the application using Kubernetes.
Exploring monitoring and logging tools.
CONCLUSION

Overall, this challenge gave me practical experience building and running a multi-container application using Docker.

I now have a better understanding of how Dockerfiles, containers, networking and Docker Compose work together to run an application.

This project will also provide a foundation for my next DevOps modules, particularly CI/CD and Kubernetes.

PROJECT STATUS: COMPLETED