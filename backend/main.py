from fastapi import FastAPI, Depends, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from . import models, schemas, database
import secrets

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allow all for now, tighten for prod
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dependency
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/promise/random", response_model=schemas.Promise)
def get_random_promise(db: Session = Depends(get_db)):
    count = db.query(models.Promise).count()
    if count == 0:
        raise HTTPException(status_code=404, detail="No promises found. Please upload promises.")
    random_offset = secrets.randbelow(count)
    promise = db.query(models.Promise).offset(random_offset).first()
    return promise

@app.post("/upload")
async def upload_file(file: UploadFile = File(...), db: Session = Depends(get_db)):
    content = await file.read()
    filename = file.filename.lower()
    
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
         raise HTTPException(status_code=400, detail="No promises found in document. Ensure format is '[Promise Text] [Book] [Chapter]:[Verse]'")

    count = 0
    for text, citation in promises_data:
        # Create promise
        db_promise = models.Promise(text=text, citation=citation)
        db.add(db_promise)
        count += 1
    
    db.commit()
    return {"message": f"Successfully parsed and added {count} promises."}

@app.get("/")
def read_root():
    return {"message": "Manna Bible Promise Generator API"}

from fastapi.staticfiles import StaticFiles
import os

# Mount static files if directory exists (for production)
if os.path.exists("static"):
    app.mount("/", StaticFiles(directory="static", html=True), name="static")
