from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

from src.utils.config import settings
from src.retrieval.retriever import Retriever


class QAChain:

    @staticmethod
    def ask(question: str):

        retrieved_docs = Retriever.get_relevant_chunks(
            question
        )

        context = "\n\n".join(
            [
                doc.page_content
                for doc, score in retrieved_docs
            ]
        )

        seen = set()
        citations = []

        for doc, score in retrieved_docs:

            source = doc.metadata.get(
                "source",
                "Unknown"
            )

            page = doc.metadata.get(
                "page",
                "N/A"
            )

            confidence = max(
                0,
                min(
                    100,
                    round(
                        (1 / (1 + float(score))) * 100,
                        2
                    )
                )
            )

            key = (source, page)

            if key not in seen:

                seen.add(key)

                citations.append({
                    "source": source,
                    "page": page,
                    "confidence": confidence,
                    "content": doc.page_content[:400]
                })

        prompt = ChatPromptTemplate.from_template(
            """
You are a helpful document question-answering assistant.

Answer ONLY using the provided context.

If the answer cannot be found in the context, say:

"I could not find the answer in the provided documents."

Context:
{context}

Question:
{question}
"""
        )

        llm = ChatOpenAI(
            model=settings.LLM_MODEL,
            api_key=settings.OPENAI_API_KEY,
            temperature=0
        )

        chain = prompt | llm

        response = chain.invoke(
            {
                "context": context,
                "question": question
            }
        )

        return {
            "answer": response.content,
            "sources": citations
        }