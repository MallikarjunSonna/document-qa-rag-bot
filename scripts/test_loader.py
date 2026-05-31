import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.append(str(project_root))

from src.ingestion.document_loader import DocumentLoader

docs = DocumentLoader.load_documents("data")

print(f"Loaded {len(docs)} documents")

if docs:
    print(docs[0].metadata)
    print(docs[0].page_content[:500])