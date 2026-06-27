import chromadb

client=chromadb.PersistentClient(
    path="vector_db"
)

collection=client.get_or_create_collection(
    name="emails"
)

def add_email(email,category,embedding):

    existing = collection.get(
        ids=[email.id]
    )

    if existing["ids"]:
        return
    
    collection.add(
        ids=[email.id],
        document=[email.body],
        embeddings=[embedding],
        metadata=[{
            "subject":email.subject,
            "sender":email.sender,
            "category":category,
            "date":str(email.date)
        }]
    )

def search_by_embedding(
    embedding,
    category,
    n_results=5
):
    return collection.query(
        query_embeddings=[embedding],
        where={"category":category},
        n_results=n_results
    )