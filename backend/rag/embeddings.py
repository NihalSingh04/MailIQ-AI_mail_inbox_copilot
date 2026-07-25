from sentence_transformers import SentenceTransformer

embedding_model=SentenceTransformer(
    "all-MiniLM-L6-v2"
)

def generate_embeddings(text:str)->list[float]:
    print("embeddings generated <<<<<<---------------->>>>>>")
    return embedding_model.encode(text).tolist()