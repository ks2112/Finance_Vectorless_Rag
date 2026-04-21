from llama_index.core import SimpleDirectoryReader
from llama_index.core import SummaryIndex
from llama_index.core import Settings
from llama_index.core.node_parser import SentenceSplitter
from llama_index.llms.openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()


#openai api key setup
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")

# configure llm
Settings.llm = OpenAI(
    model="gpt-4",
    temperature=0.2
)

#chunking strategy
Settings.node_parser = SentenceSplitter(
    chunk_size=512,
    chunk_overlap=50
)

#load docs
documents = SimpleDirectoryReader("documents").load_data()

#Load Document
index = SummaryIndex.from_documents(documents)

#query engine
query_engine = index.as_query_engine()

