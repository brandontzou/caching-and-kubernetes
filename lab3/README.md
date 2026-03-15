# Lab 3 – Documentation

## Overview

This project deploys a machine learning inference API using **FastAPI**, **Docker**, **Redis**, and **Kubernetes (Minikube)**.

The system architecture includes:

- **FastAPI API** serving housing price predictions
- **Redis** used for caching predictions
- **Docker** containerization
- **Kubernetes** deployments and services for orchestration

---

# Build

Build the Docker image:

```bash
docker build -t lab3:v2 .
```

Load the image into Minikube:

```bash
minikube image load lab3:v2
```

---

# Run

Start Minikube if not already running:

```bash
minikube start
```

Create namespace:

```bash
kubectl create namespace w255
```

Deploy Redis:

```bash
kubectl apply -f infra/deployment-redis.yaml
kubectl apply -f infra/service-redis.yaml
```

Deploy the Python API:

```bash
kubectl apply -f infra/deployment-pythonapi.yaml
kubectl apply -f infra/service-prediction.yaml
```

Verify deployments:

```bash
kubectl get pods -n w255
kubectl get svc -n w255
```

Expose the API service:

```bash
minikube service prediction-service -n w255 --url
```

Example output:

```
http://127.0.0.1:62888
```

Keep this terminal open.

---

# Test

## Health Check

```bash
curl http://127.0.0.1:62888/lab/health
```

Example response:

```
{"time":"2026-03-15T08:17:47.499245"}
```

---

## Single Prediction

```bash
curl -X POST "http://127.0.0.1:62888/lab/predict" \
-H "Content-Type: application/json" \
-d '{
  "MedInc": 8.3252,
  "HouseAge": 41.0,
  "AveRooms": 6.984127,
  "AveBedrms": 1.023810,
  "Population": 322.0,
  "AveOccup": 2.555556,
  "Latitude": 37.88,
  "Longitude": -122.23
}'
```

---

## Bulk Prediction

```bash
curl -X POST "http://127.0.0.1:62888/lab/bulk-predict" \
-H "Content-Type: application/json" \
-d '{
  "houses": [
    {
      "MedInc": 8.3252,
      "HouseAge": 41.0,
      "AveRooms": 6.984127,
      "AveBedrms": 1.023810,
      "Population": 322.0,
      "AveOccup": 2.555556,
      "Latitude": 37.88,
      "Longitude": -122.23
    },
    {
      "MedInc": 7.2574,
      "HouseAge": 52.0,
      "AveRooms": 8.288136,
      "AveBedrms": 1.073446,
      "Population": 496.0,
      "AveOccup": 2.802260,
      "Latitude": 37.85,
      "Longitude": -122.25
    }
  ]
}'
```

---

# Verify Deployment

Check that all pods are running:

```bash
kubectl get pods -n w255
```

Expected result:

```
pythonapi-xxxxx   1/1 Running
pythonapi-xxxxx   1/1 Running
pythonapi-xxxxx   1/1 Running
redis-xxxxx       1/1 Running
```