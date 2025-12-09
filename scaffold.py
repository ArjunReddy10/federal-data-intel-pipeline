import os
from pathlib import Path

ROOT = Path(__file__).parent

# Folders to create
dirs = [
    "app",
    "app/etl",
    "app/auth",
    "app/utils",
    ".github",
    ".github/workflows",
    "tests",
]

# Files to create (empty or with minimal content)
files = {
    "app/__init__.py": "",
    "app/main.py": "# FastAPI entrypoint\n",
    "app/config.py": "# Settings with Pydantic BaseSettings\n",
    "app/database.py": "# SQLAlchemy engine and Session\n",
    "app/models.py": "# ORM models (Agency, Event, etc.)\n",
    "app/schemas.py": "# Pydantic schemas\n",
    "app/deps.py": "# Dependencies (DB + auth)\n",
    "app/etl/__init__.py": "",
    "app/etl/ingest.py": "# Functions to fetch API data and load CSVs\n",
    "app/etl/transform.py": "# Cleaning and converting to models\n",
    "app/etl/load.py": "# Upsert into Postgres\n",
    "app/etl/analytics.py": "# Summary metrics and trends\n",
    "app/etl/reports.py": "# AI report generation\n",
    "app/auth/__init__.py": "",
    "app/auth/api_key.py": "# API key verification dependency\n",
    "app/utils/__init__.py": "",
    "app/utils/logging_utils.py": "# Custom logging helpers\n",
    "tests/test_etl.py": "# Basic pytest tests for ETL\n",
    "Dockerfile": "# Dockerfile for app image\n",
    "docker-compose.yml": "# Docker Compose for app + db\n",
    "requirements.txt": "# Python dependencies\n",
    ".github/workflows/ci-cd.yml": "# GitHub Actions workflow\n",
    "README.md": "# federal-data-intel-pipeline\n",
}

def main():
    for d in dirs:
        path = ROOT / d
        path.mkdir(parents=True, exist_ok=True)
        print(f"Created dir: {path}")

    # Create files
    for rel_path, content in files.items():
        file_path = ROOT / rel_path
        if not file_path.exists():
            file_path.write_text(content)
            print(f"Created file: {file_path}")
        else:
            print(f"Skipped existing file: {file_path}")


if __name__ == "__main__":
    main()
