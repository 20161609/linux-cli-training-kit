# Mission 05: Docker & Logs (Manual)

> This mission assumes you have Docker installed in your Linux environment
> (for example, WSL2 + Docker Desktop or native Docker on Linux).
>
> There is no automatic checker; use it as realistic practice.

You may initialize the workspace (optional):

```bash
python3 trainer.py init 5
cd training_workspace/mission5
```

This directory can be used to store your own test files, such as a custom
`index.html` for Nginx.

---

## Objectives

- List Docker images and containers
- Pull images from Docker Hub
- Run a container and map ports
- View container logs
- Enter a running container with `docker exec`
- Bind-mount a file from host to container
- Stop and remove containers and images

---

## Tasks

1. Show all Docker images on your system.

2. Show all running containers.

3. Pull the latest `nginx` image from Docker Hub.

4. Run an `nginx` container in the background, mapping
   host port `8080` to container port `80`.
   - Example command (adjust name as you like):

     ```bash
     docker run -d --name my-nginx -p 8080:80 nginx
     ```

   - Open a browser on your host and navigate to `http://localhost:8080`
     to confirm that Nginx is serving a page.

5. Show the logs of the running `nginx` container in real time.
   - Hint: `docker logs -f <container_id_or_name>`.

6. Execute a shell inside the running `nginx` container.
   - Hint:

     ```bash
     docker exec -it my-nginx /bin/bash
     ```

   - Inside the container, list the contents of `/usr/share/nginx/html`.

7. On the **host** (in `mission5`), create a simple `index.html`
   with any HTML content you like.

8. Stop and remove the `my-nginx` container, then run a new `nginx`
   container that **bind-mounts** your `index.html` into the container's
   `/usr/share/nginx/html/index.html`.

   - Hint:

     ```bash
     docker run -d --name my-nginx-custom -p 8080:80            -v "$(pwd)/index.html:/usr/share/nginx/html/index.html:ro"            nginx
     ```

   - Check `http://localhost:8080` again. You should see your custom page.

9. Stop and remove the `my-nginx-custom` container.

10. Remove the `nginx` image if you no longer need it.
    - Hint: `docker rmi nginx`.

Again, there is no automatic checker here. The goal is to
get comfortable with basic Docker + logs + shell commands.

---

## Suggested Commands

- `docker images`
- `docker ps`, `docker ps -a`
- `docker pull`
- `docker run`
- `docker logs -f`
- `docker exec -it`
- `docker stop`, `docker rm`
- `docker rmi`
