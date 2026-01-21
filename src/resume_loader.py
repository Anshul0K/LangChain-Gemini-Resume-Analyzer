from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader


def load_resume(pdf_path: str):
    """
    Loads a resume PDF and returns LangChain Document objects.
    """

    path = Path(pdf_path)

    if not path.exists():
        raise FileNotFoundError(f"Resume file not found at: {pdf_path}")

    loader = PyPDFLoader(str(path))
    documents = loader.load()

    return documents
