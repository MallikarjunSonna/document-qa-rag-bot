import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.append(str(project_root))

from src.embeddings.embedding_model import get_embedding_model

embeddings = get_embedding_model()

result = embeddings.embed_query(
    "What is retrieval augmented generation?"
)

print(len(result))