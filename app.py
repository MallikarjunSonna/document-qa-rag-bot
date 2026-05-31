import streamlit as st

from src.generation.qa_chain import QAChain

st.set_page_config(
    page_title="Document Q&A Bot",
    page_icon="🤖",
    layout="wide"
)

st.title("📚 Document Q&A Bot using RAG")

st.markdown(
    "Ask questions from your indexed PDF, DOCX and TXT documents."
)

with st.sidebar:

    st.header("Project Information")

    st.markdown("""
### Features

✅ PDF Loader

✅ DOCX Loader

✅ TXT Loader

✅ OpenAI Embeddings

✅ ChromaDB

✅ Semantic Search

✅ GPT-4o-mini

✅ Source Citations

✅ Confidence Scores

✅ Streamlit UI
""")

question = st.text_input(
    "Ask a question"
)

if st.button("Get Answer"):

    if question.strip():

        with st.spinner(
            "Searching documents..."
        ):

            result = QAChain.ask(question)

        st.subheader("Answer")

        st.success(
            result["answer"]
        )

        st.subheader(
            "Source Citations"
        )

        for source in result["sources"]:

            st.info(
                f"""
📄 File: {source['source']}

📃 Page: {source['page']}

🎯 Confidence: {source['confidence']}%
"""
            )

        st.subheader(
            "Retrieved Chunks"
        )

        for idx, source in enumerate(
            result["sources"],
            start=1
        ):

            with st.expander(
                f"Chunk {idx}"
            ):

                st.write(
                    source["content"]
                )