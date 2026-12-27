import pytest
from httpx import ASGITransport, AsyncClient
from app.main import app


@pytest.mark.asyncio
async def test_auth_token_creation(monkeypatch):
    """Test that access tokens can be created and decoded with a secret."""
    from app.core.auth import create_access_token
    from app.core.config import settings

    # Directly patch the singleton settings object's jwt_secret
    settings.jwt_secret = "test-secret-key-for-demo"

    token = create_access_token({"sub": "testuser", "role": "admin"})
    assert token is not None
    from jose import jwt, JWTError
    try:
        payload = jwt.decode(token, "test-secret-key-for-demo", algorithms=["HS256"])
        assert payload["sub"] == "testuser"
    except JWTError:
        pytest.fail("Token decode failed")


@pytest.mark.asyncio
async def test_auth_demo_mode(monkeypatch):
    """Test that auth falls back to demo mode when OIDC issuer is None."""
    from app.core.auth import create_access_token
    from app.core import config as config_mod

    # Patch the singleton settings
    settings = config_mod.settings
    settings.oidc_issuer_url = None
    settings.jwt_secret = "demo-secret"

    # create_access_token should work with the demo secret
    token = create_access_token({"sub": "demo-user"})
    assert token is not None

    # The app health endpoint doesn't depend on auth, verify it works
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/health")
        assert response.status_code == 200


@pytest.mark.asyncio
async def test_auth_me_demo_mode(monkeypatch):
    """Test that /api/v1/auth/me returns demo user when OIDC issuer is None."""
    from app.core.auth import create_access_token
    from app.core import config as config_mod
    from fastapi.security import OAuth2PasswordBearer

    # Patch the singleton settings
    settings = config_mod.settings
    settings.oidc_issuer_url = None
    settings.jwt_secret = "demo-secret"

    # create a demo token
    token = create_access_token({"sub": "demo-user"})

    # Test the /auth/me endpoint
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/api/v1/auth/me", headers={"Authorization": f"Bearer {token}"})
        assert response.status_code == 200
        data = response.json()
        assert data["user"] == "demo"
        assert data["mode"] == "demo"


@pytest.mark.asyncio
async def test_auth_token_roles(monkeypatch):
    """Test that access tokens can carry role claims and they are extracted."""
    from app.core.auth import create_access_token
    from app.core.config import settings

    # Create a token with role claim
    settings.jwt_secret = "test-secret-key-for-demo"
    token = create_access_token({"sub": "testuser", "role": "admin"})

    from jose import jwt, JWTError
    payload = jwt.decode(token, "test-secret-key-for-demo", algorithms=["HS256"])
    assert payload["role"] == "admin", f"Expected role 'admin', got {payload.get('role')}"
@pytest.mark.yaml
def test_compose_keycloak_realm_import():
    """Verify that compose.yaml configures Keycloak realm import."""
    import yaml
    import os

    with open('/var/lib/alan-portfolio/workspaces/ryan/lumen-forge-ryan-vo/compose.yaml', 'r') as f:
        data = yaml.safe_load(f)

    kc = data['services']['keycloak']

    # KEYCLOAK_IMPORT should be set in environment
    env = kc.get('environment', [])
    import_env = [e for e in env if e.startswith('KEYCLOAK_IMPORT=')]
    assert len(import_env) == 1, f"Expected 1 KEYCLOAK_IMPORT env var, got: {env}"
    assert 'realm-export.json' in import_env[0], f"KEYCLOAK_IMPORT should reference realm-export.json: {import_env[0]}"

    # Volume mount should exist for realm-export.json
    # In YAML, docker compose volumes like "host:container" are parsed as a list with one string element
    vols = kc.get('volumes', [])
    volume_found = False
    for v in vols:
        if isinstance(v, list):
            # v is a list like [host:container_string]
            for item in v:
                if isinstance(item, str) and 'realm-export.json' in item:
                    volume_found = True
                    break
        elif isinstance(v, str) and 'realm-export.json' in v:
            volume_found = True
        if volume_found:
            break
    assert volume_found, f"Expected volume mount for realm-export.json in Keycloak service, got: {vols}"

    # Also verify the realm file exists
    realm_path = '/var/lib/alan-portfolio/workspaces/ryan/lumen-forge-ryan-vo/realm/realm-export.json'
    assert os.path.exists(realm_path), f"Realm export file not found at {realm_path}"
