# Containerized Flask Task API

A portfolio-ready project demonstrating:

- Flask REST API development with Python
- PostgreSQL integration
- Docker-based local environment
- Git collaboration process (branching + pull requests)
- CI pipeline with GitHub Actions
- Linux-friendly automation scripts

## Tech Stack

- Python 3.11
- Flask + Flask-SQLAlchemy
- PostgreSQL 16
- Docker + Docker Compose
- Pytest + Ruff
- GitHub Actions

## API Endpoints

- `GET /health`
- `GET /api/tasks`
- `GET /api/tasks?status=todo|in_progress|done`
- `POST /api/tasks`
- `GET /api/tasks/<id>`
- `PATCH /api/tasks/<id>`
- `DELETE /api/tasks/<id>`

### Create Task Example

```bash
curl -X POST http://localhost:5000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"title":"Prepare interview","description":"Rehearse project walkthrough","status":"todo"}'
```

## Quick Start (Docker)

```bash
docker compose up --build
```

Test:

```bash
curl http://localhost:5000/health
```

## Local Dev (Linux/macOS)

```bash
bash scripts/bootstrap_linux.sh
source .venv/bin/activate
python run.py
```

## Testing and Linting

```bash
ruff check .
pytest
```

## CI Pipeline

The GitHub Actions workflow (`.github/workflows/ci.yml`) runs:

1. Dependency installation
2. Lint checks (`ruff`)
3. Test suite (`pytest`)
4. Docker build validation

## Git Collaboration Workflow

### Branching Model

- `main`: production-ready code
- `develop`: integration branch for upcoming changes
- `feature/<short-name>`: new features
- `hotfix/<short-name>`: urgent production fixes

### Suggested PR Process

1. Create branch from `develop`:
   - `git checkout -b feature/add-task-priority develop`
2. Commit in small, logical units.
3. Push branch and open PR to `develop`.
4. Require at least one review + passing CI.
5. Squash merge after approvals.

## Optional Observability Stack (Fluent Bit + Kibana)

To run with logging components:

```bash
docker compose -f docker-compose.yml -f docker-compose.observability.yml up --build
```

Then open:

- Kibana: `http://localhost:5601`
- Elasticsearch: `http://localhost:9200`

## OpenShift Deployment Manifests

Starter manifests are in `openshift/`:

- `deployment.yaml`
- `service.yaml`
- `route.yaml`

Use them as a base for cluster deployment.
