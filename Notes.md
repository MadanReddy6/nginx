# Nginx – Complete Notes

## 1. What is Nginx?

Nginx (pronounced *Engine-X*) is a high‑performance **web server**, **reverse proxy**, **load balancer**, and **HTTP cache**.

It is widely used because it is:

* Fast and lightweight
* Event‑driven (handles many connections efficiently)
* Stable and scalable

Popular users: Netflix, GitHub, Cloudflare, AWS.

---

## 2. Key Uses of Nginx

### 1. Web Server

Serves static files like HTML, CSS, JS, images.

### 2. Reverse Proxy

Receives client requests and forwards them to backend servers (Flask, Django, Node.js, etc.).

### 3. Load Balancer

Distributes traffic across multiple backend servers.

### 4. API Gateway

Handles routing, SSL, rate limiting, authentication.

### 5. Caching Server

Caches responses to improve performance.

---

## 3. Nginx Architecture

* **Master Process**

  * Reads configuration
  * Manages worker processes

* **Worker Processes**

  * Handle client requests
  * Non‑blocking & event‑driven

Why it’s fast?

* No thread per request
* Uses async I/O

---

## 4. Nginx vs Apache

| Feature      | Nginx        | Apache                 |
| ------------ | ------------ | ---------------------- |
| Architecture | Event‑driven | Process / Thread‑based |
| Performance  | High         | Moderate               |
| Static files | Very fast    | Slower                 |
| .htaccess    | ❌ No         | ✅ Yes                  |

---

## 5. Installing Nginx

### On Linux (Ubuntu)

```bash
sudo apt update
sudo apt install nginx
```

### On Windows

* Download from nginx.org
* Extract ZIP
* Run `nginx.exe`

---

## 6. Important Nginx Commands

```bash
nginx -v            # Check version
nginx -t            # Test config
nginx               # Start nginx
nginx -s reload     # Reload config
nginx -s stop       # Stop nginx
```

---

## 7. Nginx Directory Structure

```text
/etc/nginx/
 ├── nginx.conf
 ├── sites-available/
 ├── sites-enabled/
 └── conf.d/
```

| File            | Purpose              |
| --------------- | -------------------- |
| nginx.conf      | Main config file     |
| sites-available | Virtual host configs |
| sites-enabled   | Enabled sites        |

---

## 8. Basic Nginx Configuration

### Simple Web Server

```nginx
server {
    listen 80;
    server_name localhost;

    location / {
        root /var/www/html;
        index index.html;
    }
}
```

---

## 9. Reverse Proxy Example

```nginx
server {
    listen 80;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

Used for Flask / Django / FastAPI apps.

---

## 10. Load Balancing

### Upstream Configuration

```nginx
upstream backend {
    server 127.0.0.1:5000;
    server 127.0.0.1:5001;
}

server {
    listen 80;

    location / {
        proxy_pass http://backend;
    }
}
```

Load balancing methods:

* Round‑robin (default)
* Least connections
* IP hash

---

## 11. SSL / HTTPS Configuration

```nginx
server {
    listen 443 ssl;
    ssl_certificate /etc/ssl/cert.pem;
    ssl_certificate_key /etc/ssl/key.pem;
}
```

Commonly used with **Let’s Encrypt**.

---

## 12. Static File Caching

```nginx
location ~* \.(jpg|png|css|js)$ {
    expires 30d;
}
```

Improves website performance.

---

## 13. Logs in Nginx

| Log        | Path                      |
| ---------- | ------------------------- |
| Access log | /var/log/nginx/access.log |
| Error log  | /var/log/nginx/error.log  |

---

## 14. Security Best Practices

* Disable server tokens

```nginx
server_tokens off;
```

* Limit request size

```nginx
client_max_body_size 10M;
```

* Rate limiting

```nginx
limit_req_zone $binary_remote_addr zone=one:10m rate=1r/s;
```

---

## 15. Common Interview Questions

1. What is Nginx used for?
2. Difference between Nginx and Apache?
3. What is reverse proxy?
4. How does Nginx handle concurrency?
5. What is upstream in Nginx?

---

## 16. When to Use Nginx

✅ High traffic websites
✅ Microservices
✅ API gateway
✅ Load balancing
✅ Static content delivery

---

## 17. Summary

* Nginx is fast, scalable, and efficient
* Best for reverse proxy & load balancing
* Commonly used with Python, Java, Node apps

---

