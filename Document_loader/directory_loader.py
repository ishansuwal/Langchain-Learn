from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

from pathlib import Path

BASE_DIR = Path(__file__).parent

loader = DirectoryLoader(
    str(BASE_DIR / "resource"),
    glob="*.pdf",
    loader_cls=PyPDFLoader
)

docs = loader.load()

print(docs[0].page_content)

print(docs[0].metadata)