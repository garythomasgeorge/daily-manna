import fitz  # PyMuPDF
import docx
import re
from typing import List, Tuple
from io import BytesIO

# Regex to find citations.
# Matches: Book Name Chapter:Verse(s)
# Example: John 3:16, 1 John 1:9
# We use a list of common Bible books to make the regex more robust to false positives.
BIBLE_BOOKS = [
    "Genesis", "Exodus", "Leviticus", "Numbers", "Deuteronomy", "Joshua", "Judges", "Ruth",
    "1 Samuel", "2 Samuel", "1 Kings", "2 Kings", "1 Chronicles", "2 Chronicles", "Ezra",
    "Nehemiah", "Esther", "Job", "Psalms", "Proverbs", "Ecclesiastes", "Song of Solomon",
    "Isaiah", "Jeremiah", "Lamentations", "Ezekiel", "Daniel", "Hosea", "Joel", "Amos",
    "Obadiah", "Jonah", "Micah", "Nahum", "Habakkuk", "Zephaniah", "Haggai", "Zechariah",
    "Malachi", "Matthew", "Mark", "Luke", "John", "Acts", "Romans", "1 Corinthians",
    "2 Corinthians", "Galatians", "Ephesians", "Philippians", "Colossians", "1 Thessalonians",
    "2 Thessalonians", "1 Timothy", "2 Timothy", "Titus", "Philemon", "Hebrews", "James",
    "1 Peter", "2 Peter", "1 John", "2 John", "3 John", "Jude", "Revelation",
    # Abbrev could be added here if needed
]

# Construct regex pattern from book list
books_pattern = "|".join([book.replace(" ", r"\s") for book in BIBLE_BOOKS])
# Pattern: (Text) (Book) (Chapter:Verse)
CITATION_PATTERN = re.compile(
    fr"(?P<text>.*?)\b(?P<book>{books_pattern})\s+(?P<reference>\d+:\d+(?:-\d+)?)(?:\s|$)",
    re.DOTALL | re.IGNORECASE
)

def parse_text(content: str) -> List[Tuple[str, str]]:
    promises = []
    # Iterate through matches
    # Note: re.findall/finditer on DOTALL string will behave predictably if we manage the start/end
    # But since "text" is .*?, it might match too little or too much depending on greedy/lazy.
    # However, since we want "text preceding the pattern", finditer works well.
    # The issue: the "text" of the SECOND match needs to be everything after the FIRST match.
    
    last_end = 0
    for match in CITATION_PATTERN.finditer(content):
        start, end = match.span()
        # The 'text' group inside the regex captures what is immediately before the book.
        # But we really want "everything from the end of the last match up to this match".
        
        # Let's ignore the captured 'text' group for a moment and look at indices.
        # The match includes the text + citation.
        # Wait, if I use (.*?), it captures.
        
        captured_text = match.group("text").strip()
        book = match.group("book").strip()
        reference = match.group("reference").strip()
        citation = f"{book} {reference}"
        
        # We need to ensure we aren't capturing the PREVIOUS citation in the text.
        # Standard approach:
        # 1. Split text by citation pattern?
        # Or just trust the regex logic.
        
        if captured_text:
             # Basic cleanup: remove newlines/excess spaces
             clean_text = " ".join(captured_text.split())
             # Remove leading numbers (e.g. "1. ", "23 ")
             clean_text = re.sub(r'^\d+\.?\s+', '', clean_text)
             promises.append((clean_text, citation))
             
    return promises

def parse_pdf(file_bytes: bytes) -> List[Tuple[str, str]]:
    with fitz.open(stream=file_bytes, filetype="pdf") as doc:
        text = ""
        for page in doc:
            text += page.get_text()
    return parse_text(text)

def parse_docx(file_bytes: bytes) -> List[Tuple[str, str]]:
    doc = docx.Document(BytesIO(file_bytes))
    text = "\n".join([para.text for para in doc.paragraphs])
    return parse_text(text)
