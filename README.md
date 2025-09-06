# Docker + GitHub + Compose + Swarm Sample (Simple)

## Quick Start
```bash
git clone <this-repo-url>
cd docker-github-swarm-sample
docker build -t sample-app:latest .
docker run --name sample-container -p 5000:5000 sample-app:latest
```

## With Volume
```bash
docker volume create app-data
docker run --name sample-with-volume -p 5000:5000 -v app-data:/data sample-app:latest
```

## Docker Compose
```bash
docker compose up --build
# stop: docker compose down
```

## Push Image to Docker Hub (for Swarm)
```bash
docker login
docker tag sample-app:latest <your-dockerhub-username>/sample-app:latest
docker push <your-dockerhub-username>/sample-app:latest
```

## Docker Swarm (single node demo)
```bash
docker swarm init
docker stack deploy -c swarm-stack.yml mystack
docker service ls
docker service scale mystack_app=3
docker stack rm mystack
docker swarm leave --force
```
