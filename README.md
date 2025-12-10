# Minor Project 1 – Dockerized Python API with CI Integration Tests

This project demonstrates a fully automated Continuous Integration (CI) pipeline using **GitHub Actions**, **Docker**, and **Docker Compose**.

## 📌 Project Overview
You will run a Python Flask microservice and PostgreSQL database inside Docker Compose, and GitHub Actions will:
1. Build the application image  
2. Start the multi-container environment  
3. Wait until the API becomes healthy  
4. Execute integration tests inside the running API container  

---

## 📁 Repository Structure
```
minor-project-1/
├── app.py               # Flask API
├── Dockerfile           # App container definition
├── docker-compose.yml   # API + PostgreSQL environment
├── requirements.txt     # Python dependencies
├── test_app.py          # Integration test
└── .github/workflows/ci.yml   # CI automation
```

---

## 🚀 Running Locally

### 1️⃣ Start services
```
docker compose up --build
```

### 2️⃣ Check API health
```
curl http://localhost:5000/health
```

### 3️⃣ Run tests (inside container)
```
docker compose exec -T api python -m unittest test_app.py
```

### 4️⃣ Stop services
```
docker compose down -v
```

---

## 🤖 CI/CD Pipeline (GitHub Actions)
The workflow automatically:
- Builds the Docker image  
- Starts services via Docker Compose  
- Polls `/health` until status 200  
- Runs integration tests  
- Fails if API does not boot successfully  

---

## ✅ Expected Test Output
When running tests:
```
Test passed: Health check successful.
```

---

## 📦 Technologies Used
- Python 3.11  
- Flask  
- PostgreSQL  
- Docker & Docker Compose  
- GitHub Actions  
- Integration Testing (unittest)  

---

## 👨‍💻 Author
Project generated for CI/CD learning and DevOps practice.
