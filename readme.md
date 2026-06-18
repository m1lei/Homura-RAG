# Enterprise Knowledge Base Assistant

AI-powered Retrieval-Augmented Generation (RAG) system for searching and answering questions using an enterprise knowledge base.

## Overview

Данный проект это локальное RAG-приложение, разработанное на Python. Оно позволяет пользователям загружать любые .txt документы, сохраняет их в векторной бд, нарезает на чанки
, на основе пользовательского запроса и контекста состовляет промпт для LLM.
---

## Features

* Document ingestion
* Automatic document chunking
* Embedding generation using Ollama
* Vector search with Qdrant
* Retrieval-Augmented Generation (RAG)
* FastAPI REST API
* Fully local inference
* OOP architecture

---


## Technology Stack

Backend

* Python 3.12
* FastAPI

AI

* Ollama
* qwen3:4b
* nomic-embed-text-v2-moe

Database

* Qdrant

Infrastructure

* Docker
* Docker Compose

---

## RAG Pipeline

### Document ingestion

1. Upload document
2. Split into chunks
3. Generate embeddings
4. Store vectors in Qdrant

### Question answering

1. User submits a question
2. Generate query embedding
3. Retrieve Top-K relevant chunks
4. Build prompt
5. Send prompt to Ollama
6. Return generated answer with sources

---

## REST API

### Upload document

```http
POST /documents
```

Request

```json
{
    "path": "[str]"
}
```

Response

```json
{
    "status": "success"
}
```

---

### Ask a question

```http
POST /ask
```

Request

```json
{
  "question": "Сколько состовляет компенсация расходов на интернет, при дистанционной работе?"
}
```

Response

```json
{
    "status": "200",
    "answer": "4.2. Компенсация расходов на интернет составляет 1500 рублей в месяц."
}
```

---


## Installation

### Clone repository

```bash
git clone 

cd 
```

---

## Requirements

Before starting, make sure the following software is installed:

* Python 3.12+
* Docker
* Docker Compose
* Ollama

---

## Install Python dependencies

```bash
uv sync
```

---

## Pull Ollama models

```bash
ollama pull qwen3:4b

ollama pull nomic-embed-text
```

---

## Start Ollama

```bash
ollama serve
```

---

## Start Qdrant

```bash
docker compose up -d
```
---

## Run FastAPI

```bash
uvicorn src.api.app:app --reload
```

Application will be available at:

```text
http://127.0.0.1:8000
```

Swagger UI:

```text
http://127.0.0.1:8000/docs
```
