import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.append(str(project_root))

from src.ingestion.document_loader import DocumentLoader
from src.chunking.text_splitter import ChunkProcessor

docs = DocumentLoader.load_documents("data")

chunks = ChunkProcessor.split_documents(docs)

print(f"Total Chunks: {len(chunks)}")

print("\nMetadata:")
print(chunks[0].metadata)

print("\nChunk Preview:")
print(chunks[0].page_content[:500])