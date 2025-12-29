import sys
import os
import re

# Add project root to path to allow imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from backend.database import SessionLocal, engine
import backend.models as models

def cleanup_verses():
    db = SessionLocal()
    try:
        promises = db.query(models.Promise).all()
        print(f"Checking {len(promises)} promises for cleanup...")
        
        updated_count = 0
        for promise in promises:
            # Match strictly "Number." or "Number " at start
            # Regex: ^\d+\.?\s+
            new_text = re.sub(r'^\d+\.?\s+', '', promise.text)
            
            if new_text != promise.text:
                print(f"Cleaning: '{promise.text}' -> '{new_text}'")
                promise.text = new_text
                updated_count += 1
        
        if updated_count > 0:
            db.commit()
            print(f"Successfully cleaned {updated_count} promises.")
        else:
            print("No promises needed cleanup.")
            
    except Exception as e:
        print(f"Error during cleanup: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    cleanup_verses()
