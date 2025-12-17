# SHL GenAI Assessment Recommendation System

This project implements a GenAI-powered assessment recommendation system built on top of SHL’s public product catalog.  
The system accepts a natural language query or job description and returns a ranked and balanced list of relevant **SHL individual test solutions**.

---

## 🚀 Problem Statement

Recruiters and hiring managers often struggle to identify the most suitable assessments for a role using keyword-based filters.  
This project aims to simplify and automate this process by building an intelligent recommendation engine that:

- Understands hiring intent from natural language
- Retrieves semantically relevant SHL assessments
- Balances technical and behavioral skill requirements
- Returns structured, explainable recommendations

---

## 🧠 Solution Overview

The system is designed using a **Retrieval-Augmented Generation (RAG)** style architecture.

### High-level flow:
**User Query → Embedding → Vector Search → Balanced Filtering → Recommendations**

---

## 🏗️ Architecture & Pipeline

### 1. Data Ingestion
- Scrapes SHL’s live product catalog from the official website
- Crawls all paginated catalog pages across product types
- Filters **only individual test solutions**
- Ignores pre-packaged job solutions (as required)
- Final dataset contains **518 individual assessments**

### 2. Embedding & Vector Storage
- Assessment metadata (name + description) is converted into dense embeddings
- Embeddings are stored in a **persistent ChromaDB vector store**
- Ensures fast semantic search and reproducibility

### 3. Retrieval Layer
- User query is converted into an embedding
- Semantic similarity search retrieves top candidate assessments
- Retrieval is recall-heavy to avoid missing relevant tests

### 4. Balancing Logic
- Applies rule-based post-processing to ensure:
  - Removal of job-solution bundles
  - Balanced mix of technical and behavioral assessments when needed
- Improves practical usability and Recall@10

### 5. API Layer
- Implemented using **FastAPI**
- Exposes endpoints exactly as specified by SHL
- Returns results in structured JSON format

### 6. Evaluation
- Uses SHL-provided dataset only for evaluation and prediction generation
- Outputs results in the required CSV format
- Optimized for **Mean Recall@10**

---

## 🧪 Example Query

**Input**
“Looking for a Java developer who can collaborate with business teams”
**Output**
- Core Java assessments
- Java EE / Framework tests
- Professional / business-oriented assessments
- No pre-packaged job solutions

---

## 🛠️ Tech Stack

- **Python 3.12**
- **FastAPI** – Backend API
- **SentenceTransformers** – Semantic embeddings
- **ChromaDB** – Vector database
- **BeautifulSoup & Requests** – Web scraping
- **Uvicorn** – ASGI server

---

## 📂 Project Structure
shl-genai-recommender/api
                     /data
                          /processed/shl_individual_tests.csv
                          /raw/Gen_AI Dataset.xlsx
                          /vector_store
                    /embeddings
                            /build_vector_store.py
                    /evaluations
                               /generate_predictions.py
                    /ingestion
                            /scrape_individual_tests.py
                    /predictions
                    /retrieval
                            /balancer.py
                            /retriever.py
                            /test_retrieval.py
                    /venv
                    /README.md
                    /requirements.txt
                    /predictions.csv

│
├── ingestion/              # Web scraping & catalog creation
├── embeddings/             # Embedding generation & vector store
├── retrieval/              # Retrieval & balancing logic
├── api/                    # FastAPI endpoints
├── evaluation/             # Prediction & evaluation scripts
├── data/
│   ├── raw/                # Provided evaluation dataset
│   ├── processed/          # Cleaned catalog CSV
│   └── vector_store/       # Persistent ChromaDB files
│
├── submission_predictions.csv
├── requirements.txt
└── README.md

