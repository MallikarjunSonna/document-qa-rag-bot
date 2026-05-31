import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.append(str(project_root))

from src.retrieval.retriever import Retriever

query = "What is self-attention?"

results = Retriever.get_relevant_chunks(query)

print(f"\nRetrieved {len(results)} chunks\n")

for i, doc in enumerate(results, start=1):

    print(f"\n--- Chunk {i} ---")

    print("Metadata:")
    print(doc.metadata)

    print("\nContent:")
    print(doc.page_content[:500])