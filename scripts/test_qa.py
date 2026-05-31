import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.append(str(project_root))

from src.generation.qa_chain import QAChain

result = QAChain.ask(
    "What is self-attention?"
)

print("\nANSWER:\n")
print(result["answer"])

print("\nSOURCES:\n")

for source in result["sources"]:
    print(source)