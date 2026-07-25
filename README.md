# Federal Data Intelligence Pipeline

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-API-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-4169E1?logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white)](https://www.docker.com/)
[![CI](https://github.com/ArjunReddy10/federal-data-intel-pipeline/actions/workflows/ci-cd.yml/badge.svg)](https://github.com/ArjunReddy10/federal-data-intel-pipeline/actions/workflows/ci-cd.yml)

A production-oriented data engineering service that ingests API or CSV data, validates and normalizes records, stores them in PostgreSQL, and exposes analytics through a secured FastAPI interface.

## Why this project matters

This repository demonstrates an end-to-end backend workflow rather than an isolated notebook: ingestion, transformation, persistence, analytics, authentication, testing, containerization, and continuous integration are implemented as one system.

## Capabilities

- Ingest JSON records from external APIs.
- Upload and process CSV datasets.
- Clean, validate, and normalize operational data with Pandas and Pydantic.
- Persist relational data through SQLAlchemy and PostgreSQL.
- Expose summary metrics, recent trends, and daily reports through FastAPI.
- Protect endpoints with API-key authentication.
- Generate optional AI-assisted narrative reports when an OpenAI API key is configured.
- Run the application and database consistently with Docker Compose.
- Execute automated tests on pushes and pull requests through GitHub Actions.

## Architecture

```mermaid
flowchart LR
    A[API or CSV input] --> B[Ingestion]
    B --> C[Validation and transformation]
    C --> D[(PostgreSQL)]
    D --> E[Analytics service]
    E --> F[FastAPI endpoints]
    E --> G[Optional AI report]
```

## API surface

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `POST` | `/ingest/from-api` | Fetch and ingest JSON data from a remote API |
| `POST` | `/ingest/from-file` | Upload and ingest a CSV dataset |
| `GET` | `/analytics/summary` | Return aggregate metrics |
| `GET` | `/analytics/trends?days=7` | Return recent event-volume trends |
| `GET` | `/reports/daily` | Generate an executive-style daily report |

## Quick start

### Docker Compose

```bash
git clone https://github.com/ArjunReddy10/federal-data-intel-pipeline.git
cd federal-data-intel-pipeline
docker compose up --build
```

Open the interactive API documentation at [http://localhost:8000/docs](http://localhost:8000/docs). Use the configured `x-api-key` value when authorizing requests.

To enable AI-assisted reports, provide an environment variable before starting the stack:

```bash
export OPENAI_API_KEY=your_key_here
docker compose up --build
```

> The default database credentials and API key in `docker-compose.yml` are intended only for local development. Override them in any shared or deployed environment.

## Run tests

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest
```

## Project structure

```text
app/
├── auth/          # API-key authentication
├── etl/           # Ingestion, transformation, loading, analytics, reports
├── utils/         # Logging utilities
├── main.py        # FastAPI routes
├── models.py      # SQLAlchemy models
└── schemas.py     # Pydantic schemas
tests/             # Automated ETL tests
.github/workflows/ # Continuous integration
Dockerfile
docker-compose.yml
```

## Engineering highlights

- Clear separation between transport, ETL, persistence, and reporting layers.
- Dependency-injected secured database sessions.
- Reproducible local infrastructure with application and database containers.
- Automated test execution using Python 3.11 in GitHub Actions.

## Next improvements

- Add database migrations with Alembic.
- Expand unit and integration test coverage.
- Add pagination, structured error responses, and request tracing.
- Deploy to a managed cloud platform with secret management and observability.

## Author

**Arjun Banda** — M.S. Computer Science student and Research Assistant at Virginia Commonwealth University

[Portfolio](https://arjunreddy10.github.io/arjun-portfolio/) · [LinkedIn](https://www.linkedin.com/in/arjun-banda) · [GitHub](https://github.com/ArjunReddy10)
