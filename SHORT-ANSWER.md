# Short Answer Questions

## What are the benefits of caching?

Caching stores the results of expensive computations so they can be reused instead of recalculated. This reduces latency for repeated requests and significantly improves system performance. It also reduces load on backend services such as machine learning models or databases.

## What is the difference between Docker and Kubernetes?

Docker is a platform used to package applications and their dependencies into containers so they run consistently across environments. Kubernetes is a container orchestration system that manages how those containers are deployed, scaled, and maintained across a cluster of machines. So Docker creates containers while Kubernetes manages and operates them at scale.

## What does a kubernetes `deployment` do, how is this different from a `service`?

A Kubernetes deployment manages the lifecycle of application pods, including creating replicas, updating versions, and ensuring the desired number of pods are running. A service provides a stable network endpoint that allows other applications or users to access those pods. Essentially, deployments manage the application instances while services expose them for communication.

## In our simplified use case, why should we only have 1 redis replica instead of 3?

In lab 3 Redis is used as a simple cache and doesn't require high availability or distributed consistency. Running multiple Redis replicas would require additional configuration for replication and synchronization, which is unnecessary for this use case. Using a single Redis instance keeps the system simpler while still providing the performance benefits of caching.
