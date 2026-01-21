from langchain_text_splitters import RecursiveCharacterTextSplitter

def clean_split(documents):
    """Clean and split the documents into smaller chunks."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=100,
    )
    return splitter.split_documents(documents)