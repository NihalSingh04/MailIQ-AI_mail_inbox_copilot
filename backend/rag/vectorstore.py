import chromadb

client=chromadb.PersistentClient(
    path="vector_db"
)

collection=client.get_or_create_collection(
    name="emails"
)

def add_email(email,embedding):
    collection.add(
        ids=[email.id],
        document=[email.body],
        embeddings=[embedding],
        metadata=[{
            "subject":email.subject,
            "sender":email.sender,
            "date":str(email.date)
        }]
    )

def search_by_embedding(
    embedding,
    n_results=5
):
    return collection.query(
        query_embeddings=[embedding],
        n_results=n_results
    )