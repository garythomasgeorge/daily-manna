import sys
import os
from sqlalchemy.orm import Session
from backend.database import SessionLocal, engine
import backend.models as models
import backend.parser as parser

# Initialize DB
models.Base.metadata.create_all(bind=engine)

def seed_data():
    db = SessionLocal()
    pdf_path = "backend/Bible Promises 2025.pdf"
    
    if not os.path.exists(pdf_path):
        print(f"Error: {pdf_path} not found.")
        return

    print(f"Reading {pdf_path}...")
    try:
        with open(pdf_path, "rb") as f:
            content = f.read()
            promises = parser.parse_pdf(content)
            
        if not promises:
            print("No promises found in PDF.")
            return

        print(f"Found {len(promises)} promises. Inserting into database...")
        
        count = 0
        for text, citation in promises:
            # Check for duplicates (optional but good)
            exists = db.query(models.Promise).filter(models.Promise.text == text).first()
            if not exists:
                db_promise = models.Promise(text=text, citation=citation)
                db.add(db_promise)
                count += 1
        
        db.commit()
        print(f"Successfully added {count} new promises.")
        
    except Exception as e:
        print(f"Error processing PDF: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    seed_data()
