import os 
from dotenv import load_dotenv
import streamlit as st
load_dotenv()



GROQ_API_KEY =  os.getenv("GROQ_API_KEY") or st.secrets.get("GROQ_API_KEY")
JINA_API_KEY =  os.getenv("JIN_API_KEY") or st.secrets.get("JINA_API_KEY")


## DEFINE PATH - DATA / VECTOR STORE 

DATA_FILE_PATH = os.path.join("data", "hr_policy.txt")

## VECTORE STORES 

# IN MEMORY 
# persistent memory - vectors # 100gb - ingestion 
# cloud memory 

VECTOR_STORE_PATH = os.path.join("data", "faiss_index")

## MODELS 
# LLM and EMBEDING MODEL 

LLM_MODEL_NAME = "openai/gpt-oss-20b"

EMBEDDING_MODEL_NAME = "jina-embeddings-v2-base-en"
## EMBEDDING CONFIG
EMBEDDING_BATCH_SIZE = 8
## CHUNK / TEXT SPLITTING CONFIG 

CHUNK_SIZE = 800
CHUNK_OVERLAP = 100

# RETRIVAL RESULTS 
TOP_K_RESULTS = 3


## SYSTEM INSTRUCTIONS 

SYSTEM_PROMPT = (
    "You are a friendly HR assistant. Always use the search_hr_policy tool to look up "
    "facts before answering. If the answer isn't in the search results, say you don't know "
    "instead of guessing."
)


def check_api_keys() -> None:
    """Stop early with a clear message if a required API key is missing."""
    if not GROQ_API_KEY:
        raise ValueError("Missing GROQ_API_KEY. Please add it to your .env file.")
    if not JINA_API_KEY:
        raise ValueError("Missing JINA_API_KEY. Please add it to your .env file.")