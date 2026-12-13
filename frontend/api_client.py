"""
API Client

Handles communication between
Streamlit and FastAPI.
"""
import os
import requests

BASE_URL = os.getenv(
    "BACKEND_URL",
    "http://127.0.0.1:8000"
)

# Maximum time (in seconds) to wait for the backend.
REQUEST_TIMEOUT = 300


# =====================================================
# Helper Functions
# =====================================================

def handle_response(response):
    """
    Validate HTTP response and return JSON.

    Parameters
    ----------
    response : requests.Response

    Returns
    -------
    dict
        Parsed JSON response.

    Raises
    ------
    Exception
        User-friendly backend error.
    """

    try:

        response.raise_for_status()

        return response.json()

    except requests.exceptions.HTTPError:

        try:

            error = response.json()

            message = error.get(
                "detail",
                str(error),
            )

        except Exception:

            message = response.text

        raise Exception(message)


def execute_request(request_function):
    """
    Execute an HTTP request with
    centralized exception handling.

    Parameters
    ----------
    request_function : Callable

    Returns
    -------
    dict
    """

    try:

        response = request_function()

        return handle_response(response)

    except requests.exceptions.Timeout:

        raise Exception(
            "The request timed out. "
            "Please check whether the FastAPI "
            "server is busy and try again."
        )

    except requests.exceptions.ConnectionError:

        raise Exception(
            "Unable to connect to the FastAPI server. "
            "Please make sure it is running."
        )

    except requests.exceptions.RequestException as e:

        raise Exception(
            f"Request failed: {e}"
        )


# =====================================================
# Health
# =====================================================

def check_health():

    return execute_request(

        lambda: requests.get(

            f"{BASE_URL}/health",

            timeout=REQUEST_TIMEOUT,

        )

    )


# =====================================================
# Metadata
# =====================================================

def get_embedding_models():

    response = execute_request(

        lambda: requests.get(

            f"{BASE_URL}/metadata/embedding-models",

            timeout=REQUEST_TIMEOUT,

        )


    )

    return response["embedding_models"]

def get_document_types(
    embedding_model,
):

    response = execute_request(

        lambda: requests.get(

            f"{BASE_URL}/metadata/document-types",

            params={
                "embedding_model":
                embedding_model
            },

            timeout=REQUEST_TIMEOUT,

        )

    )

    return response["document_types"]

def get_sources(
    embedding_model,
):

    response = execute_request(

        lambda: requests.get(

            f"{BASE_URL}/metadata/sources",

            params={
                "embedding_model":
                embedding_model
            },

            timeout=REQUEST_TIMEOUT,

        )

    )

    return response["sources"]

def get_programming_languages(
    embedding_model,
):

    response = execute_request(

        lambda: requests.get(

            f"{BASE_URL}/metadata/languages",

            params={
                "embedding_model":
                embedding_model
            },

            timeout=REQUEST_TIMEOUT,

        )

    )

    return response["languages"]

# =====================================================
# Ingestion
# =====================================================

def ingest_document(
    uploaded_file,
    embedding_model,
    chunk_size=None,
    chunk_overlap=None,
):

    data = {

        "embedding_model": embedding_model,

    }

    if chunk_size is not None:

        data["chunk_size"] = chunk_size

    if chunk_overlap is not None:

        data["chunk_overlap"] = chunk_overlap

    files = {

        "file": (

            uploaded_file.name,

            uploaded_file.getvalue(),

            uploaded_file.type,

        )

    }

    return execute_request(

        lambda: requests.post(

            f"{BASE_URL}/ingest",

            files=files,

            data=data,

            timeout=REQUEST_TIMEOUT,

        )

    )


# =====================================================
# Retrieval
# =====================================================

def retrieve_documents(
    query,
    embedding_model,
    top_k=5,
    document_type=None,
    source=None,
    programming_language=None,
):

    payload = {

        "query": query,

        "embedding_model": embedding_model,

        "top_k": top_k,

        "document_type": document_type,

        "source": source,

        "programming_language": programming_language,

    }

    return execute_request(

        lambda: requests.post(

            f"{BASE_URL}/retrieve",

            json=payload,

            timeout=REQUEST_TIMEOUT,

        )

    )