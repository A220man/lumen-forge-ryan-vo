from fastapi import APIRouter, Depends, HTTPException, status, Request
from fastapi.responses import JSONResponse, RedirectResponse

from app.core.auth import create_access_token, get_current_user
from app.core.config import settings
import base64
import hashlib
import secrets
import urllib.parse
import httpx


router = APIRouter(prefix="/auth", tags=["auth"])


def _generate_pkce():
    """Generate PKCE code verifier and challenge."""
    code_verifier = secrets.token_urlsafe(32)
    code_challenge = base64.urlsafe_b64encode(
        hashlib.sha256(code_verifier.encode()).digest()
    ).rstrip(b'=').decode()
    return code_verifier, code_challenge


def _build_keycloak_auth_url(redirect_uri: str, state: str) -> tuple[str, str]:
    """Build Keycloak authorization URL with PKCE.

    Returns (auth_url, code_verifier).
    """
    keycloak_url = f"{settings.oidc_issuer_url}/protocol/openid-connect/auth"
    code_verifier, code_challenge = _generate_pkce()

    params = {
        "response_type": "code",
        "client_id": settings.oidc_client_id,
        "redirect_uri": redirect_uri,
        "scope": "openid profile email",
        "code_challenge": code_challenge,
        "code_challenge_method": "S256",
        "state": state,
        "prompt": "select_account",
    }

    query = urllib.parse.urlencode(params)
    auth_url = f"{keycloak_url}?{query}"
    return auth_url, code_verifier


@router.get("/login")
async def login():
    """Initiate OIDC Keycloak login flow.

    In demo mode, generate a local token for testing.
    In production, redirect to Keycloak authorization endpoint with PKCE.
    """
    if not settings.oidc_issuer_url:
        # Demo mode: create a test token for development
        token_data = {"sub": "demo-user", "role": "viewer"}
        token = create_access_token(data=token_data)
        return {"token": token, "mode": "demo"}

    # Production: redirect to Keycloak with PKCE
    state = secrets.token_urlsafe(16)
    auth_url, code_verifier = _build_keycloak_auth_url(
        redirect_uri=f"{settings.frontend_url}/callback", state=state
    )

    # Embed code_verifier in the redirect URL so callback can read it
    # In production, use server-side session storage instead
    redirect_with_code = f"{auth_url}&code_verifier={code_verifier}"

    return RedirectResponse(url=redirect_with_code)


@router.get("/callback")
async def callback(request: Request):
    """Handle OIDC Keycloak callback.

    In demo mode, create a session token. In production, exchange code for tokens.
    """
    if not settings.oidc_issuer_url:
        # Demo mode: create a test token
        token_data = {"sub": "demo-user", "role": "viewer"}
        token = create_access_token(data=token_data)
        return JSONResponse(content={"token": token, "mode": "demo"})

    # Production: exchange authorization code for tokens
    query_params = request.query_params
    code = query_params.get("code")
    code_verifier = query_params.get("code_verifier")

    if not code:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Missing authorization code",
        )

    # Exchange code for tokens via Keycloak token endpoint
    token_url = f"{settings.oidc_issuer_url}/protocol/openid-connect/token"

    token_data = {
        "grant_type": "authorization_code",
        "code": code,
        "redirect_uri": f"{settings.frontend_url}/callback",
        "client_id": settings.oidc_client_id,
        "code_verifier": code_verifier,
    }

    async with httpx.AsyncClient() as client:
        try:
            token_response = await client.post(token_url, data=token_data, timeout=10.0)
            token_response.raise_for_status()
            tokens = token_response.json()
            access_token = tokens.get("access_token")
            if not access_token:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="No access token in Keycloak response",
                )
        except httpx.HTTPError as e:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Failed to exchange code for tokens: {str(e)}",
            )

    # Return access token for demo-mode-like usage in production
    return {"token": access_token, "mode": "production"}


@router.post("/logout")
async def logout():
    """Handle user logout.

    In demo mode, simply clear the session. In production, redirect to Keycloak.
    """
    if not settings.oidc_issuer_url:
        return JSONResponse(content={"message": "Logged out (demo mode)"})

    # Production: redirect to Keycloak logout endpoint
    logout_url = f"{settings.oidc_issuer_url}/protocol/openid-connect/logout?redirect_uri={settings.frontend_url}/"

    return JSONResponse(content={"logout_url": logout_url, "mode": "production"})


@router.get("/me")
async def me(current_user: dict = Depends(get_current_user)):
    """Return current authenticated user info."""
    return {"user": current_user["user"], "mode": "demo" if not settings.oidc_issuer_url else "production"}
