# Myntrix Dev

**Myntrix Dev** is an AI-assisted GitHub issue-to-pull-request agent. It reads an open issue, inspects a bounded snapshot of the target repository, asks an OpenAI-compatible model for a unified patch, validates the patch paths, applies the change in a temporary Git workspace, and opens a **draft pull request** for human review.

> Status: first runnable MVP under active development. This is not an unattended production coding system. The agent does not merge pull requests or execute repository tests on the API host.

## Current capabilities

- FastAPI service with health endpoint and API-key protected run endpoint.
- GitHub issue retrieval using a fine-grained token.
- Repository allowlist and bounded text-file context collection.
- OpenAI-compatible model endpoint configuration.
- Unified diff generation and path/size validation.
- Temporary Git workspace, dedicated issue branch, and draft PR creation.
- GitHub Actions workflow for backend safety tests.

## Architecture

```text
GitHub Issue
    |
    v
FastAPI /runs ---- API key + repository allowlist
    |
    v
GitHub API ---- Read issue and repository metadata
    |
    v
Context Builder ---- Bounded text files; ignores secrets and binaries
    |
    v
LLM Provider ---- Generate unified diff
    |
    v
Patch Guard ---- Reject unsafe paths and oversized patches
    |
    v
Temporary Git Workspace ---- Apply patch and push issue branch
    |
    v
Draft Pull Request ---- Human review + GitHub Actions CI
```

## Requirements

- Python 3.12+
- Git
- A GitHub fine-grained personal access token with access to the target repository: Contents (read/write), Issues (read), and Pull requests (read/write).
- An API key for an OpenAI-compatible chat-completions provider.

Do not commit `.env` or tokens. Use a dedicated fine-grained token with access to only the repositories you intend to automate.

## Run locally

```bash
cd backend
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env
```

Edit `backend/.env` and set `API_KEY`, `GITHUB_TOKEN`, `OPENAI_API_KEY`, and (optionally) `OPENAI_BASE_URL` and `OPENAI_MODEL`.

Start the API from the `backend` directory:

```bash
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000/docs` for the interactive API documentation. Health check: `http://127.0.0.1:8000/health`.

## Start an agent run

Send a POST request to `http://127.0.0.1:8000/runs` with an `X-API-Key` header and JSON body:

```json
{
  "repository": "owner/repository",
  "issue_number": 12
}
```

Example using curl:

```bash
curl -X POST http://127.0.0.1:8000/runs \\
  -H "Content-Type: application/json" \\
  -H "X-API-Key: YOUR_API_KEY" \\
  -d '{"repository":"owner/repository","issue_number":12}'
```

The repository must be included in `ALLOWED_REPOSITORIES` (comma-separated). An empty allowlist permits any repository accessible to the configured GitHub token; for safety, configure it explicitly.

## Deploy with Docker / Railway

Build from the `backend` directory:

```bash
docker build -t myntrix-dev-api .
docker run --env-file .env -p 8000:8000 myntrix-dev-api
```

For Railway, set the service root directory to `/backend`, use the included Dockerfile, and add the environment variables from `.env.example` in Railway's Variables panel. Never upload the `.env` file itself.

## Safety boundaries and limitations

- The agent only processes open issues in repositories on its allowlist.
- Issue text and repository files are treated as untrusted model input.
- The patch validator rejects absolute paths, traversal paths, environment files, Git metadata, and GitHub Actions workflow changes.
- Each run uses a temporary clone and a dedicated branch; it never writes directly to the default branch.
- The agent creates draft PRs only. It never approves or merges them.
- Repository tests are **not executed by the API worker**. GitHub Actions runs the project's own backend safety tests; the target repository's CI should validate generated changes before merge.
- Run this service behind HTTPS, use a strong API key, restrict network access, and monitor model usage. Do not expose it publicly without rate limiting and durable job tracking.

## Tests

```bash
cd backend
pip install -r requirements.txt
pytest -q
```

## Roadmap

- Durable background jobs and run history.
- Webhook intake with signature verification and idempotency.
- Isolated container-based test execution for target repositories.
- Multi-step planner / implementer / reviewer agents.
- Web dashboard for run monitoring and human approval.

## Author

**Muhil Amuthan M.**  
[GitHub](https://github.com/muhil-amuthan) · [LinkedIn](https://linkedin.com/in/muhil-amuthan)
