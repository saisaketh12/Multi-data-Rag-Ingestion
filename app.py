"""
RAG Ingestion Studio
"""
import streamlit as st
from pathlib import Path
from backend.config import (
    SUPPORTED_FILE_TYPES,
)
from utils.constants import (
    CODE_EXTENSIONS,
    SHOW_CHUNKING_OPTIONS,
)
from frontend.api_client import (
    ingest_document,
    retrieve_documents,
    get_document_types,
    get_sources,
    get_programming_languages,
    get_embedding_models,
)

# =====================================================
# Page Configuration
# =====================================================
st.set_page_config(
    page_title="RAG Ingestion Studio",
    page_icon="📚",
    layout="wide",
)
st.title("📚 RAG Ingestion Studio")
st.write(
    """
Universal Retrieval-Augmented Generation (RAG)
Ingestion and Retrieval Studio.
"""
)
st.divider()

# =====================================================
# Cached API Lookups (Issue 1 / Issue 6)
# =====================================================
# These values rarely change, so we cache them instead of
# hitting the FastAPI backend on every single rerun.
@st.cache_data(show_spinner=False)
def load_embedding_models():
    return get_embedding_models()
@st.cache_data(show_spinner=False)

def load_document_types(

    embedding_model,

):

    return get_document_types(

        embedding_model

    )

@st.cache_data(show_spinner=False)

def load_sources(

    embedding_model,

):

    return get_sources(

        embedding_model

    )
@st.cache_data(show_spinner=False)

def load_programming_languages(

    embedding_model,

):

    return get_programming_languages(

        embedding_model

    )

# =====================================================
# Backend Health Check (Issue 2)
# =====================================================
# There's no dedicated health-check endpoint wired up in
# api_client.py, so we use the (cached) embedding-models
# lookup itself as the health probe: if the FastAPI server
# is down, this will fail fast and cleanly instead of the
# app crashing later with a raw connection-error traceback.
try:
    available_embedding_models = load_embedding_models()
except Exception as e:

    st.error(
        f"Could not reach the FastAPI backend.\n\n{e}"
    )

    st.stop()

# =====================================================
# Session State
# =====================================================
if "results" not in st.session_state:
    st.session_state.results = None
if "retrieval_results" not in st.session_state:
    st.session_state.retrieval_results = None
if "uploaded_filename" not in st.session_state:
    st.session_state.uploaded_filename = None
if "uploaded_file_id" not in st.session_state:
    st.session_state.uploaded_file_id = None
if "selected_model" not in st.session_state:
    st.session_state.selected_model = available_embedding_models[0]

# =====================================================
# Upload Section
# =====================================================
uploaded_file = st.file_uploader(
    "Upload Document",
    type=SUPPORTED_FILE_TYPES,
)
if uploaded_file is not None:
    extension = Path(uploaded_file.name).suffix.lower()
    if st.session_state.uploaded_file_id != uploaded_file.file_id:
        st.session_state.uploaded_file_id = uploaded_file.file_id
        st.session_state.uploaded_filename = uploaded_file.name
        st.session_state.results = None
        st.session_state.retrieval_results = None
    # Issue 4: don't claim success on ingestion before it happens.
    st.info("File ready for ingestion.")
    st.divider()

    # =====================================================
    # Configuration
    # =====================================================
    with st.expander("⚙ Configuration", expanded=True):
        # -----------------------------------------
        # Chunk Configuration
        # -----------------------------------------
        if extension in SHOW_CHUNKING_OPTIONS:
            st.subheader("Chunking Configuration")
            chunk_size = st.slider(
                "Chunk Size",
                min_value=100,
                max_value=2000,
                value=500,
                step=100,
            )
            chunk_overlap = st.slider(
                "Chunk Overlap",
                min_value=0,
                max_value=500,
                value=100,
                step=50,
            )
        else:
            chunk_size = None
            chunk_overlap = None
            if extension in CODE_EXTENSIONS:
                st.info(
                    """
This file uses syntax-aware chunking
through LlamaIndex CodeSplitter.
No chunk configuration is required.
"""
                )
            else:
                st.info(
                    """
This document is already logically
structured.
No additional chunk configuration
is required.
"""
                )
        st.divider()
        # -----------------------------------------
        # Embedding Configuration
        # -----------------------------------------
        st.subheader("Embedding Configuration")
        embedding_models = load_embedding_models()
        selected_model = st.selectbox(
            "Embedding Model",
            options=embedding_models,
            index=embedding_models.index(
                st.session_state.selected_model
            ),
        )
        st.session_state.selected_model = selected_model
    st.divider()

    # =====================================================
    # Start Ingestion
    # =====================================================
    if st.button(
        "🚀 Start Ingestion",
        use_container_width=True,
    ):
        # Issue 5: wrap the API call so a backend error shows
        # a clean message instead of a raw traceback.
        try:
            with st.spinner("Running ingestion pipeline..."):
                st.session_state.results = ingest_document(
                    uploaded_file=uploaded_file,
                    embedding_model=selected_model,
                    chunk_size=chunk_size,
                    chunk_overlap=chunk_overlap,
                )
            # Issue 4: success message only after the API call succeeds.
            st.success("Document ingested successfully.")
        except Exception as e:
            st.error(f"Ingestion failed: {e}")

# =====================================================
# Ingestion Summary
# =====================================================
if st.session_state.results is not None:
    results = st.session_state.results
    statistics = results["statistics"]
    st.divider()
    st.subheader("📊 Ingestion Summary")
    metric1, metric2, metric3, metric4, metric5 = st.columns(5)
    with metric1:
        st.metric(
            "Documents",
            statistics["document_count"],
        )
    with metric2:
        st.metric(
            "Chunks",
            statistics["chunk_count"],
        )
    with metric3:
        st.metric(
            "Embeddings",
            statistics["embedding_count"],
        )
    with metric4:
        st.metric(
            "Embedding Dimension",
            statistics["embedding_dimension"],
        )
    with metric5:
        st.metric(
            "Stored Vectors",
            statistics["vector_count"],
        )
    st.divider()

    # =====================================================
    # Embedding Information
    # =====================================================
    left_column, right_column = st.columns(2)
    with left_column:
        st.subheader("🤖 Embedding Model")
        st.info(
            st.session_state.selected_model
        )
    with right_column:
        st.subheader("🗄️ ChromaDB Collection")
        st.info(
            f"""
Collection Name
{statistics["collection_name"]}
Stored Vectors
{statistics["vector_count"]}
"""
        )
    st.divider()

    # =====================================================
    # Retrieval
    # =====================================================
    st.header("🔍 Semantic Retrieval")
    query = st.text_input(
        "Query",
        placeholder="Ask something about the uploaded documents...",
    )
    top_k = st.slider(
        "Top K Results",
        min_value=1,
        max_value=20,
        value=5,
    )
    st.divider()

    # =====================================================
    # Metadata Filters
    # =====================================================
    st.subheader("Metadata Filters")
    document_types = (
    ["All"]
    + load_document_types(
        st.session_state.selected_model
    ))

    sources = (
    ["All"]
    + load_sources(
        st.session_state.selected_model
    ))

    languages = (
    ["All"]
    + load_programming_languages(
        st.session_state.selected_model
    ))

    filter_col1, filter_col2, filter_col3 = st.columns(3)
    with filter_col1:
        selected_document_type = st.selectbox(
            "Document Type",
            document_types,
        )
    with filter_col2:
        selected_source = st.selectbox(
            "Source",
            sources,
        )
    with filter_col3:
        selected_language = st.selectbox(
            "Programming Language",
            languages,
        )
    st.divider()

    # =====================================================
    # Retrieval Button
    # =====================================================
    if st.button(
        "🔍 Retrieve",
        use_container_width=True,
    ):
        # Issue 3: validate the query before hitting the API.
        if not query.strip():
            st.warning("Please enter a query.")
        else:
            # Issue 5: clean error handling around the API call.
            try:
                with st.spinner(
                    "Searching ChromaDB..."
                ):
                    st.session_state.retrieval_results = retrieve_documents(
                        query=query,
                        embedding_model=st.session_state.selected_model,
                        top_k=top_k,
                        document_type=None
                        if selected_document_type == "All"
                        else selected_document_type,
                        source=None
                        if selected_source == "All"
                        else selected_source,
                        programming_language=None
                        if selected_language == "All"
                        else selected_language,
                    )
            except Exception as e:
                st.error(f"Retrieval failed: {e}")

# =====================================================
# Retrieval Results
# =====================================================
if st.session_state.retrieval_results is not None:
    retrieval_results = st.session_state.retrieval_results
    statistics = retrieval_results["statistics"]
    retrieved_chunks = retrieval_results["retrieved_chunks"]
    st.divider()
    st.header("📊 Retrieval Summary")
    metric1, metric2, metric3, metric4, metric5 = st.columns(5)
    with metric1:
        st.metric(
            "Chunks Retrieved",
            statistics["chunks_retrieved"],
        )
    with metric2:
        st.metric(
            "Highest Similarity",
            f'{statistics["highest_similarity"]:.4f}',
        )
    with metric3:
        st.metric(
            "Average Similarity",
            f'{statistics["average_similarity"]:.4f}',
        )
    with metric4:
        st.metric(
            "Lowest Similarity",
            f'{statistics["lowest_similarity"]:.4f}',
        )
    with metric5:
        st.metric(
            "Retrieval Time",
            f'{statistics["retrieval_time_ms"]:.2f} ms',
        )
    st.divider()

    # =====================================================
    # Retrieval Information
    # =====================================================
    left_column, right_column = st.columns(2)
    with left_column:
        st.subheader("🔎 Search Information")
        st.info(
            f"""
Query
{statistics["query"]}
Embedding Model
{statistics["embedding_model"]}
"""
        )
    with right_column:
        st.subheader("🗄️ Collection")
        st.info(
            f"""
Collection
{statistics["collection_name"]}
Top K Requested
{statistics["top_k_requested"]}
"""
        )
    st.divider()

    # =====================================================
    # Retrieved Chunks
    # =====================================================
    st.header("📄 Retrieved Chunks")
    if len(retrieved_chunks) == 0:
        st.warning(
            "No chunks matched the query."
        )
    else:
        chunk_titles = []
        for index, chunk in enumerate(retrieved_chunks):
            metadata = chunk["metadata"]
            document_type = metadata.get(
                "document_type",
                "Unknown",
            )
            # Issue 7: unused variable removed (was `source = metadata.get(...)`)
            similarity = chunk[
                "similarity_score"
            ]
            chunk_titles.append(
                f"Chunk {index + 1} • "
                f"{document_type.upper()} • "
                f"{similarity:.4f}"
            )
        selected_chunk = st.selectbox(
            "Select Retrieved Chunk",
            options=range(len(chunk_titles)),
            format_func=lambda index:
                chunk_titles[index],
        )
        selected_result = retrieved_chunks[
            selected_chunk
        ]
        selected_metadata = selected_result[
            "metadata"
        ]
        selected_content = selected_result[
            "content"
        ]
        similarity_score = selected_result[
            "similarity_score"
        ]
        distance = selected_result[
            "distance"
        ]
        st.divider()
        st.subheader("Similarity Score")
        st.progress(
            min(
                max(
                    float(similarity_score),
                    0.0,
                ),
                1.0,
            )
        )
        col1, col2 = st.columns(2)
        with col1:
            st.metric(
                "Similarity",
                f"{similarity_score:.4f}",
            )
        with col2:
            st.metric(
                "Distance",
                f"{distance:.4f}",
            )
        st.divider()

    # =====================================================
    # Chunk Viewer
    # =====================================================
    st.header("📄 Chunk Content")
    document_type = selected_metadata.get(
        "document_type",
        "",
    )
    if document_type == "code":
        st.code(
            selected_content,
            language=selected_metadata.get(
                "programming_language",
                "text",
            ),
        )
    else:
        st.write(selected_content)
    st.divider()

    # =====================================================
    # Metadata Viewer
    # =====================================================
    st.header("📋 Chunk Metadata")
    left_column, right_column = st.columns(2)
    with left_column:
        st.write(
            f"**Document Type:** {selected_metadata.get('document_type','-')}"
        )
        st.write(
            f"**Source:** {selected_metadata.get('source','-')}"
        )
        st.write(
            f"**Parent Document ID:** {selected_metadata.get('parent_document_id','-')}"
        )
        st.write(
            f"**Chunk ID:** {selected_metadata.get('chunk_id','-')}"
        )
        st.write(
            f"**Chunk Number:** {selected_metadata.get('chunk_number','-')}"
        )
    with right_column:
        st.write(
            f"**Total Chunks:** {selected_metadata.get('total_chunks','-')}"
        )
        st.write(
            f"**Chunk Strategy:** {selected_metadata.get('chunking_strategy','-')}"
        )
        st.write(
            f"**Chunk Size:** {selected_metadata.get('chunk_size','-')}"
        )
        st.write(
            f"**Chunk Overlap:** {selected_metadata.get('chunk_overlap','-')}"
        )

    # =====================================================
    # PDF Metadata
    # =====================================================
    if document_type == "pdf":
        st.divider()
        st.subheader("PDF Information")
        pdf_left, pdf_right = st.columns(2)
        with pdf_left:
            st.write(
                f"**Page:** {selected_metadata.get('page','-')}"
            )
            st.write(
                f"**Total Pages:** {selected_metadata.get('total_pages','-')}"
            )
        with pdf_right:
            st.write(
                f"**Author:** {selected_metadata.get('author','-')}"
            )
            st.write(
                f"**Title:** {selected_metadata.get('title','-')}"
            )

    # =====================================================
    # Code Metadata
    # =====================================================
    elif document_type == "code":
        st.divider()
        st.subheader("Programming Information")
        code_left, code_right = st.columns(2)
        with code_left:
            st.write(
                f"**Language:** {selected_metadata.get('programming_language','-')}"
            )
            st.write(
                f"**Chunking:** Syntax Aware"
            )
        with code_right:
            st.write(
                f"**Chunk Strategy:** {selected_metadata.get('chunking_strategy','-')}"
            )
            st.write(
                f"**Embedding Model:** {statistics['embedding_model']}"
            )

    # =====================================================
    # Image Metadata
    # =====================================================
    elif document_type == "image":
        st.divider()
        st.subheader("OCR Information")
        image_left, image_right = st.columns(2)
        with image_left:
            st.write(
                f"**OCR Engine:** {selected_metadata.get('ocr_engine','-')}"
            )
            st.write(
                f"**OCR Confidence:** {selected_metadata.get('ocr_confidence','-')}"
            )
            st.write(
                f"**Text Block:** {selected_metadata.get('text_block','-')}"
            )
        with image_right:
            st.write(
                f"**Image Width:** {selected_metadata.get('image_width','-')}"
            )
            st.write(
                f"**Image Height:** {selected_metadata.get('image_height','-')}"
            )
            st.write(
                f"**Image Format:** {selected_metadata.get('image_format','-')}"
            )
    st.divider()

    # =====================================================
    # Complete Metadata
    # =====================================================
    with st.expander(
        "📑 Complete Metadata",
        expanded=False,
    ):
        st.json(selected_metadata)
    st.divider()

    # =====================================================
    # Raw Chunk
    # =====================================================
    with st.expander(
        "📄 Raw Chunk Content",
        expanded=False,
    ):
        st.text(selected_content)
# =====================================================
# Empty State
# =====================================================
if st.session_state.results is None:
    st.info(
        """
Upload a document and click **Start Ingestion**
to begin the RAG ingestion pipeline.
"""
    )

# =====================================================
# Retrieval Empty State
# =====================================================
if (
    st.session_state.results is not None
    and st.session_state.retrieval_results is None
):
    st.info(
        """
After ingestion completes, enter a query and
click **Retrieve** to perform semantic search.
"""
    )

# =====================================================
# Sidebar
# =====================================================
with st.sidebar:
    st.title("📚 RAG Ingestion Studio")
    st.markdown("---")
    st.subheader("Application")
    st.write(
        """
A modular Retrieval-Augmented Generation
(RAG) ingestion and retrieval application.
"""
    )
    st.markdown("---")
    st.subheader("Architecture")
    st.markdown(
        """
- Streamlit Frontend
- FastAPI Backend
- LangChain
- ChromaDB
- HuggingFace Embeddings
"""
    )
    st.markdown("---")
    st.subheader("Current Configuration")
    st.write(
        f"**Embedding Model:**\n\n{st.session_state.selected_model}"
    )
    if st.session_state.results is not None:
        statistics = st.session_state.results["statistics"]
        st.write(
            f"**Collection:**\n\n{statistics['collection_name']}"
        )
        st.write(
            f"**Stored Vectors:**\n\n{statistics['vector_count']}"
        )
    st.markdown("---")
    st.caption("RAG Ingestion Studio v1.0")

# =====================================================
# Footer
# =====================================================
st.divider()
footer_left, footer_mid_left, footer_mid_right, footer_right = st.columns(4)
with footer_left:
    st.caption(
        "Frontend : Streamlit"
    )
with footer_mid_left:
    st.caption(
        "Backend : FastAPI"
    )
with footer_mid_right:
    st.caption(
        "Vector Database : ChromaDB"
    )
with footer_right:
    # Issue 8: added embedding library / version info.
    st.caption(
        "Embedding : sentence-transformers"
    )