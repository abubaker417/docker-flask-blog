## Overview

This project demonstrates a simple blog backend using **Flask** with **SQLite database**.  
The database is stored in a **Docker volume** for persistence, and the container runs on a **custom network**.  

All Docker images are ready to push to **Docker Hub**.

---

# Step 1 – Build Docker Image
docker build -t abubaker417/flask-blog backend/.

# Step 2 – Create Docker Volume
docker volume create blogdata

# Step 3 – Create Custom Network
docker network create blognet

# Step 4 – Run Backend Container
docker run -d \
  --name blog-backend \
  --network blognet \
  -p 5000:5000 \
  -v blogdata:/data \
  abubaker417/flask-blog


# /data inside container → volume blogdata

Ensures SQLite DB persists across container restarts.

# Step 5 – Test API
Add a post
curl -X POST http://localhost:5000/posts \
  -H "Content-Type: application/json" \
  -d '{"title":"My First Post", "content":"Hello Docker Blog!"}'

# Get all posts
curl http://localhost:5000/posts

# Step 6 – Restart Container & Verify Persistence
docker rm -f blog-backend

docker run -d \
  --name blog-backend2 \
  --network blognet \
  -p 5000:5000 \
  -v blogdata:/data \
  yourdockerhub/flask-blog

curl http://localhost:5000/posts


Posts remain in database — volume ensures persistence.

# Step 7 – Push Image to Docker Hub
docker login
docker push abubaker417/flask-blog

Notes
**Custom network (blognet)** allows connecting multiple containers (frontend, backend) in the future.  
**Volume (blogdata)** ensures database persistence.  
Flask app runs on port **5000** inside container, mapped to host port 5000.  
