from pathlib import Path


def save_uploaded_file(uploaded_file, upload_directory):
    """
    Save the uploaded file to the specified directory.

    Parameters
    ----------
    uploaded_file : UploadedFile
        File uploaded using Streamlit.

    upload_directory : Path
        Folder where the file should be saved.

    Returns
    -------
    Path
        Path of the saved file.
    """

    # Create directory if it doesn't exist
    upload_directory.mkdir(parents=True, exist_ok=True)

    # Full path where file will be saved
    file_path = upload_directory / uploaded_file.name

    # Save file
    with open(file_path, "wb") as file:
        file.write(uploaded_file.getbuffer())

    return file_path