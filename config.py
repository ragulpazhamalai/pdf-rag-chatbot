from dotenv import load_dotenv

load_dotenv()

# Models

EMBEDDING_MODEL = "text-embedding-3-small"

LLM_MODEL = "gpt-4o-mini"

TEMPERATURE = 0

# Chunking

CHUNK_SIZE = 1000

CHUNK_OVERLAP = 200

# Paths

PDF_PATH = "data/ML_cheatsheets.pdf"

CHROMA_DB = "chroma_db"

TOP_K = 3