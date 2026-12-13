from pathlib import Path

import streamlit as st

from backend.config import UPLOAD_DIR, SUPPORTED_FILE_TYPES
from utils.file_utils import save_uploaded_file


st.title("📤 Upload Document")

uploaded_file = st.file_uploader(
    label="Choose a document",
    type=SUPPORTED_FILE_TYPES
)

if uploaded_file is not None:

    saved_path = save_uploaded_file(
        uploaded_file,
        UPLOAD_DIR
    )

    st.success("File uploaded successfully!")

    st.subheader("File Details")

    st.write(f"**File Name:** {uploaded_file.name}")

    st.write(f"**File Size:** {uploaded_file.size} bytes")

    st.write(f"**Saved Location:** {saved_path}")

    st.write(f"**File Type:** {Path(uploaded_file.name).suffix}")