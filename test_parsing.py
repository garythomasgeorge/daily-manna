import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from backend.parser import parse_text

sample_text = """
The Lord is my shepherd. Psalms 23:1
For God so loved the world. John 3:16
"""

print("Testing parser with sample text...")
promises = parse_text(sample_text)
print(f"Found {len(promises)} promises.")
for i, (text, citation) in enumerate(promises):
    print(f"Promise {i+1}: '{text}' -> Citation: '{citation}'")

if len(promises) == 2:
    print("SUCCESS: Found expected number of promises.")
else:
    print("FAILURE: Did not find expected promises.")
    sys.exit(1)
