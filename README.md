# Gavins IT Ticket App - Docker and Kubernetes Project

This project is a IT Help Desk Ticket application built with Python Flask and deployed using Docker and Kubernetes.

## Project Overview

The application allows users to submit basic IT support tickets with a name, issue, priority, and status. I built this project to practice containerization, local deployment, Kubernetes workloads, service exposure, scaling, and basic troubleshooting.

## Tools Used

- Python Flask
- Docker
- Docker Compose
- Kubernetes
- kubectl
- VS Code
- GitHub

## Skills Demonstrated

- Built a basic Flask web application
- Created a Dockerfile to containerize the app
- Built and ran a Docker image locally
- Used Docker Compose to manage the app container
- Created Kubernetes Deployment and Service YAML files
- Deployed the app to a local Kubernetes cluster
- Exposed the application using a Kubernetes Service
- Used port-forwarding to access the app locally
- Scaled the application to multiple replicas
- Used kubectl commands to check pods, services, deployments, and logs

## Commands Used

bash
py -m pip install -r requirements.txt
py app.py

docker build -t itticket-app:latest .
docker run -p 5000:5000 itticket-app

docker compose up --build
docker compose down

kubectl apply -f k8s/
kubectl get pods
kubectl get services
kubectl get deployments
kubectl port-forward service/itticket-service 8080:5000
kubectl scale deployment itticket-app --replicas=3
kubectl logs deployment/itticket-app
kubectl delete -f k8s/