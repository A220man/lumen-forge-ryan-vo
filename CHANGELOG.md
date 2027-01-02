# Changelog

## 1.15.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.14.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.13.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.12.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.11.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.10.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.9.1 — OIDC authentication checkpoint

### Added
- Backend RS256 JWT token verification with Keycloak JWKS integration (`backend/app/core/auth.py`)
- Protected API endpoint `/api/v1/auth/me` requiring authentication dependency
- OIDC configuration via compose.yaml with Keycloak service and realm-export.json
- Demo mode fallback when no OIDC issuer is configured for local development
- Auth test suite (`backend/tests/test_auth.py`) with token creation, demo mode, and /me endpoint tests

### Changed
- Updated `feature-plan.json` to track auth-oidc feature in_progress status
- Updated `PLAN.md` to reflect auth-oidc checkpoint progress

Known issues: Frontend PKCE login flow and sessionStorage pending

## 1.9.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.8.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.7.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.7.1 — OIDC authentication checkpoint

### Added
- Backend auth test (`backend/tests/test_auth.py`) verifying token creation and demo mode fallback
- OIDC configuration in compose.yaml with Keycloak service and realm-export.json
- Demo mode support in `backend/app/core/auth.py` when no OIDC issuer is configured

### Changed
- Updated `feature-plan.json` to track auth-oidc feature in_progress status
- Updated `PLAN.md` to reflect auth-oidc checkpoint progress

Known issues: Frontend PKCE login flow and protected API endpoints pending

## 1.6.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.5.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.4.0 — work-in-progress checkpoint

### Fixed
- Fixed `datetime.utcnow()` deprecation warning in `backend/app/services/github_sync.py` by using timezone-aware `datetime.now(timezone.utc)`

## 1.3.0 — work-in-progress checkpoint

### Added
- Structured logging in AI analysis service (`backend/app/services/ai_analysis.py`)
  - INFO: LLM client initialization, analysis start/completion with metrics
  - DEBUG: prompt construction, API calls, response parsing
  - WARNING: missing API key on analysis request
  - ERROR: provider API failures with status codes
  - Exception logging with context for unexpected failures

## 1.2.0 — work-in-progress checkpoint

### Added
- Frontend issue list with filtering (state, search, label), sorting, and pagination
- Frontend issue detail view with body, comments, and AI analysis display
- Advisory labeling on all AI-generated content
- Three complete workflows: browse issues, search/filter issues, analyze issue with AI
- 8 backend tests covering sync, pagination, filtering, detail, analysis, and LLM client behavior
- Frontend tests for issue list loading, error states, and empty states
- Security: LLM API keys only used server-side, never exposed to frontend
- Security: LLM provider errors surfaced clearly without fabricating successful responses
- Security: AI analysis opt-in only, requires explicit LLM_API_KEY configuration

## [1.1.1] - code quality improvements

### Fixed
- Fixed `datetime.utcnow()` deprecation warnings in models by using timezone-aware `datetime.now(timezone.utc)`
- Removed monkey-patching of `IssueAnalysis` model in API layer; now uses proper service functions from `github_sync.py`
- Cleaned up unused imports in `backend/app/api/issues.py`

## [1.1.0] - work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## [1.0.0] - 2025-10-15

### Added
- FastAPI backend with health check endpoint (`/health`)
- React + TypeScript + Vite frontend with health display
- Docker Compose orchestration for backend and frontend
- GitHub Actions CI workflow (backend tests, frontend tests, Docker builds)
- SQLite database with SQLAlchemy async ORM
- Configuration management with Pydantic Settings
- Basic project structure: backend/app/{api,services,models,core}, frontend/src
- Backend tests with pytest + httpx
- Frontend tests with Vitest + React Testing Library
- Non-root Dockerfiles for both services
- README with architecture, API reference, and AI/ML evaluation section
- MIT License
- Portfolio metadata (portfolio.json)

### Security
- Demo mode restricted to localhost
- No hardcoded credentials
- OIDC-ready configuration structure

## [1.0.0] - 2025-10-22

### Added
- Rust tracking issue dashboard with 8 built-in tracking issues (specialization, extern types, pointer metadata, secure random, impl trait in type aliases, ascii::Char, int_roundings, coroutines)
- GitHub issue sync endpoint (`POST /api/v1/issues/sync`) fetches and stores issues with comments
- Issue list API with pagination, filtering by state/search/label (`GET /api/v1/issues`)
- Issue detail API with full comments (`GET /api/v1/issues/{id}`)
- AI-powered issue analysis endpoint (`POST /api/v1/issues/{id}/analyze`) with multi-provider LLM support (OpenAI-compatible, Anthropic, Gemini, Ollama)
- Analysis history storage and retrieval (`GET /api/v1/issues/{id}/analyses`)
- Frontend issue list with filtering (state, search, label), sorting, and pagination
- Frontend issue detail view with body, comments, and AI analysis display
- Advisory labeling on all AI-generated content
- Three complete workflows: browse issues, search/filter issues, analyze issue with AI
- 8 backend tests covering sync, pagination, filtering, detail, analysis, and LLM client behavior
- Frontend tests for issue list loading, error states, and empty states
- Security: LLM API keys only used server-side, never exposed to frontend
- Security: LLM provider errors surfaced clearly without fabricating successful responses
- Security: AI analysis opt-in only, requires explicit LLM_API_KEY configuration
## 1.12.0 — OIDC authentication checkpoint (this round)

### Added
- Backend auth API (`backend/app/api/auth.py`) implements PKCE login initiation, callback token exchange, and logout with both demo and production modes
- Backend `get_current_user` validates Keycloak RS256 JWT tokens via JWKS cache with lazy fetch
- Demo mode fallback when `OIDC_ISSUER_URL` is not configured
- Frontend auth hook (`frontend/src/auth.ts`) with `sessionStorage` token management, `login()`, `logout()`, and `useAuth()` hook
- Frontend login redirect to Keycloak authorization URL with PKCE code_challenge S256
- Protected API endpoints require authentication dependency

### Changed
- Updated `PLAN.md` auth-oidc status to `in_progress`
- Updated `feature-plan.json` to reflect auth-oidc progress
- Backward-compatible: existing demo mode tests continue to pass

Known issues: Frontend PKCE callback token exchange and protected route integration pending
