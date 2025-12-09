
# Federal Data Intelligence Pipeline

A secure, end-to-end **data engineering and intelligence automation system** designed to ingest, clean, transform, analyze, and report on federal-style operational datasets.  
Built using **Python, FastAPI, PostgreSQL, Docker, CI/CD, and optional AI-based reporting**.

This project demonstrates enterprise-grade skills required for roles such as **Federal Data Engineer Intern** at IBM.

---

##  Features

### 1. Data Ingestion
- Load data from **public APIs** (JSON)
- Upload and ingest **CSV datasets**
- Automatic normalization into tabular form

### 2. Data Validation & Cleaning
- Schema validation via **Pydantic**
- Handles missing values, outliers, formatting errors

### 3. Data Transformation
- Converts raw data into relational models:
  - `agencies`
  - `events`
  - `metrics`
- Supports aggregation, trend extraction, anomaly detection

### 4. Data Storage
- Stores validated records in a **PostgreSQL** database  
- Uses **SQLAlchemy ORM** for modeling and persistence

### 5. FastAPI Service Layer
API Endpoints:

| Endpoint | Method | Description |
|---------|--------|-------------|
| `/ingest/from-api` | POST | Pull data from external API and ingest |
| `/ingest/from-file` | POST | Upload CSV and process |
| `/analytics/summary` | GET | Summary metrics |
| `/analytics/trends` | GET | Event trends for N days |
| `/reports/daily` | GET | AI-powered executive report |

### 6. AI-Powered Reporting (Optional)
If `OPENAI_API_KEY` is provided, the system will:
- Summarize metrics
- Detect trends
- Generate narrative intelligence

### 7. Dockerized Deployment
Includes:
- `app` container (FastAPI)
- `db` container (PostgreSQL)

### 8. CI/CD with GitHub Actions
Automated:
- Dependency installation
- Tests
- Ready for Docker build/deploy

---

## Project Architecture

federal-data-intel-pipeline/
├── app/
│   ├── main.py               # FastAPI entrypoint
│   ├── config.py             # Settings via BaseSettings
│   ├── database.py           # SQLAlchemy DB connection
│   ├── models.py             # ORM models
│   ├── schemas.py            # Pydantic schemas
│   ├── deps.py               # API key + DB dependencies
│   ├── etl/
│   │   ├── ingest.py         # Load CSV/API data
│   │   ├── transform.py      # Clean + validate + normalize
│   │   ├── load.py           # Insert into DB
│   │   ├── analytics.py      # Metrics + trends
│   │   └── reports.py        # AI executive report
│   ├── auth/api_key.py       # API key authentication
│   └── utils/logging_utils.py
├── tests/
│   └── test_etl.py           # Unit tests
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── .github/workflows/ci-cd.yml

---

##  Installation & Setup

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd federal-data-intel-pipeline

2. Optional .env file

OPENAI_API_KEY=your_key_here
API_KEY=supersecretapikey


⸻

Running with Docker (Recommended)

docker-compose up --build

Open API docs at:

http://localhost:8000/docs

Click Authorize and enter:

x-api-key: supersecretapikey


⸻

Example API Usage

Ingest from an external API

curl -X POST "http://localhost:8000/ingest/from-api?url=https://example.com/api" \
  -H "x-api-key: supersecretapikey"

Upload CSV for ingestion

curl -X POST "http://localhost:8000/ingest/from-file" \
  -H "x-api-key: supersecretapikey" \
  -F "file=@data.csv"

Get Summary Metrics

curl -X GET "http://localhost:8000/analytics/summary" \
  -H "x-api-key: supersecretapikey"

AI-Powered Report

curl -X GET "http://localhost:8000/reports/daily" \
  -H "x-api-key: supersecretapikey"


⸻

  Tech Stack
	•	FastAPI
	•	PostgreSQL
	•	SQLAlchemy
	•	Pandas
	•	OpenAI API (optional)
	•	Docker & Docker Compose
	•	GitHub Actions

⸻

Key Skills Demonstrated (For Recruiters)

This project demonstrates:
	•	End-to-end ETL engineering
	•	API development & microservices
	•	Secure API key authentication
	•	Data modeling & SQL
	•	Cloud-ready deployment (Docker)
	•	AI-enhanced analytics
	•	CI/CD engineering
	•	Clean architecture & documentation

These skills strongly align with IBM Federal / Data Engineering requirements.

⸻

Running Tests

pytest -q


⸻

 Future Enhancements
	•	Anomaly detection (ML)
	•	JWT authentication
	•	Streamlit dashboard
	•	Airflow / Prefect orchestration
	•	Full cloud deploy (AWS / IBM Cloud)

⸻

Author

Arjun Reddy Banda
MS in Computer Science, VCU
Graduating Dec 2025
Portfolio: https://arjunreddy10.github.io/Arjun–portfolio/

