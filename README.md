# L1 Chatbot

## Setup

```bash
pip install -r requirements.txt
```

## Run Locally

```bash
uvicorn app.main:app --reload
```

## Run Tests

```bash
pytest -v
```

## Build Docker Image

```bash
docker build -t l1-chatbot .
```

## Run Docker Container

```bash
docker run -p 8000:8000 --env-file .env l1-chatbot
```

## Run with Docker Compose

```bash
docker compose up
```