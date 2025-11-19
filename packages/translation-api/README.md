
## Docker
docker build -t argos .
docker run  -p 15050:5000 -d argos 

 docker buildx build --platform linux/amd64,linux/arm64 

## Docker Compose

docker compose build --builder multi-builder
docker compose push
