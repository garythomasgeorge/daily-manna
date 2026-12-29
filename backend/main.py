import base64
import hashlib
import hmac
import os
import secrets
import time
from typing import Optional

from fastapi import Depends, FastAPI, File, Header, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session

from . import database, models, parser, schemas

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI()

cors_origins = [
    origin.strip()
    for origin in os.environ.get(
        "CORS_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173"
    ).split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

TOKEN_TTL_SECONDS = 8 * 60 * 60


def _get_admin_credentials() -> tuple[str, str]:
    username = os.environ.get("ADMIN_USERNAME", "admin")
    password = os.environ.get("ADMIN_PASSWORD", "")
    if not password:
        raise HTTPException(
            status_code=503,
            detail="Admin authentication is not configured on the server.",
        )
    return username, password


def _create_admin_token(username: str, secret_key: str) -> str:
    expires_at = int(time.time()) + TOKEN_TTL_SECONDS
    payload = f"{username}:{expires_at}"
    sig = hmac.new(
        secret_key.encode("utf-8"), payload.encode("utf-8"), hashlib.sha256
    ).hexdigest()
    return base64.urlsafe_b64encode(f"{payload}:{sig}".encode("utf-8")).decode("ascii")


def require_admin(authorization: Optional[str] = Header(default=None)) -> str:
    admin_username, admin_password = _get_admin_credentials()
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Unauthorized")
    token = authorization[len("Bearer "):].strip()
    try:
        decoded = base64.urlsafe_b64decode(token.encode("ascii")).decode("utf-8")
        user, exp_str, sig = decoded.rsplit(":", 2)
        exp = int(exp_str)
        if exp <= int(time.time()):
            raise ValueError("expired")
        expected_sig = hmac.new(
            admin_password.encode("utf-8"),
            f"{user}:{exp_str}".encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()
        if not (
            secrets.compare_digest(user.encode("utf-8"), admin_username.encode("utf-8"))
            and secrets.compare_digest(sig.encode("utf-8"), expected_sig.encode("utf-8"))
        ):
            raise ValueError("mismatch")
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid or expired session.")
    return user


# Dependency
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/auth/login")
def login(credentials: schemas.LoginRequest):
    admin_username, admin_password = _get_admin_credentials()
    username_ok = secrets.compare_digest(
        credentials.username.encode("utf-8"), admin_username.encode("utf-8")
    )
    password_ok = secrets.compare_digest(
        credentials.password.encode("utf-8"), admin_password.encode("utf-8")
    )
    if not (username_ok and password_ok):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {
        "token": _create_admin_token(admin_username, admin_password),
        "username": admin_username,
    }


@app.get("/promise/random", response_model=schemas.Promise)
def get_random_promise(db: Session = Depends(get_db)):
    count = db.query(models.Promise).count()
    if count == 0:
        raise HTTPException(status_code=404, detail="No promises found. Please upload promises.")
    random_offset = secrets.randbelow(count)
    promise = db.query(models.Promise).offset(random_offset).first()
    return promise


@app.post("/upload")
async def upload_file(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    _admin: str = Depends(require_admin),
):
    content = await file.read()
    filename = (file.filename or "").lower()

    promises_data = []
    try:
        if filename.endswith(".pdf"):
            promises_data = parser.parse_pdf(content)
        elif filename.endswith(".docx"):
            promises_data = parser.parse_docx(content)
        else:
            # Attempt text parse
            text = content.decode("utf-8")
            promises_data = parser.parse_text(text)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error parsing file: {str(e)}")

    if not promises_data:
        raise HTTPException(
            status_code=400,
            detail="No promises found in document. Ensure format is '[Promise Text] [Book] [Chapter]:[Verse]'",
        )

    count = 0
    for text, citation in promises_data:
        # Create promise
        db_promise = models.Promise(text=text, citation=citation)
        db.add(db_promise)
        count += 1

    db.commit()
    return {"message": f"Successfully parsed and added {count} promises."}


# Mount static files if directory exists (for production)
STATIC_DIR = os.path.realpath("static")
if os.path.isdir(STATIC_DIR):
    assets_dir = os.path.join(STATIC_DIR, "assets")
    if os.path.isdir(assets_dir):
        app.mount("/assets", StaticFiles(directory=assets_dir), name="assets")

    @app.get("/")
    @app.get("/{full_path:path}")
    def serve_spa(full_path: str = ""):
        if full_path:
            requested = os.path.realpath(os.path.join(STATIC_DIR, full_path))
            if requested.startswith(STATIC_DIR + os.sep) and os.path.isfile(requested):
                return FileResponse(requested)
        return FileResponse(os.path.join(STATIC_DIR, "index.html"))

