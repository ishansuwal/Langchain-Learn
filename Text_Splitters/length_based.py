from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

from pathlib import Path

file_path = Path(__file__).parent / "VQA Assistant Prototype Technical Documentation (1).pdf"

loader = PyPDFLoader(str(file_path))

text = '''We spend so much time waiting for the storm to pass that we forget how to dance in the rain. 
Every ordinary Tuesday holds a quiet magic if you slow down long enough to notice the light hitting the kitchen floor
or the sound of someone laughing in the next room.
The information you consume each day is the soil from which your future thoughts grow. 
Be gentle with yourself while you plant better seeds. Real change rarely happens in a sudden, dramatic flash;
it happens in the tiny, uncelebrated choices you make when no one is watching.'''


docs = loader.load()

splitter = CharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=0,
    separator=''
)

# result = splitter.split_text(text)

result = splitter.split_documents(docs)

print(result[0].page_content)