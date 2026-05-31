import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.append(str(project_root))

from src.ingestion.document_loader import DocumentLoader
from src.chunking.text_splitter import ChunkProcessor
from src.vectorstore.chroma_manager import ChromaManager


def main():

    docs = DocumentLoader.load_documents("data")

    chunks = ChunkProcessor.split_documents(docs)

    ChromaManager.create_vectorstore(chunks)

    print("\nIndexing Completed Successfully")


if __name__ == "__main__":
    main()