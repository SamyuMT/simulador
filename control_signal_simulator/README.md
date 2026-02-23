# Control Signal Simulator — Docker image

This repository contains a small Flask app to simulate control signals (open/closed loop). Below are steps to build, tag and push a Docker image to your Docker Hub account, and an example `docker-compose` snippet to run it with Traefik.

1) Build and tag (replace `YOUR_DOCKERHUB_USER`):

```bash
docker build -t yourdockerhubuser/control-signal-simulator:latest .
```

2) Login and push:

```bash
docker login
docker push yourdockerhubuser/control-signal-simulator:latest
```

3) Run locally mapping port 5000:

```bash
docker run -e PORT=5000 -p 5000:5000 yourdockerhubuser/control-signal-simulator:latest
```

4) Example `docker-compose` service (for your VPS). Adjust image name and Traefik labels as needed:

```yaml
services:
  control-simulator:
    image: yourdockerhubuser/control-signal-simulator:latest
    environment:
      - PORT=5000
    ports:
      - "5000:5000"
    labels:
      - "traefik.enable=true"
      - "traefik.http.routers.control-simulator.rule=Host(`simulador.example.com`)"
      - "traefik.http.services.control-simulator.loadbalancer.server.port=5000"

```

Notes:
- The container listens on `0.0.0.0` and uses the `PORT` env var. Traefik should route to the container port (5000 by default).
- If you need tweaks (smaller image, custom user, TLS settings), tell me and I can adjust the Dockerfile and README.
