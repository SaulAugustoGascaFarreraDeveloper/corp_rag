import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).parent))
from ingest import ingest_documents

EMBEDDINGS_MODEL = "paraphrase-multilingual-MiniLM-L12-v2"

CHROMA_PATH = "../embeddings/chroma_db"

COLLECTION_NAME = "celupal_kb"

BATCH_SIZE = 16

def chroma_initializer(chroma_path: str,collection_name: str):
    Path(chroma_path).mkdir(parents=True,exist_ok=True)

    client = chromadb.PersistentClient(path=chroma_path)

    collection = client.get_or_create_collection(collection_name,metadata={"hnsw:space":'cosine'})

    return client,collection


def load_model(model_name: str) -> SentenceTransformer:
    print(f"Loading model: {model_name}")
    model = SentenceTransformer(model_name)
    print(f"Loaded model - embeddings dimension: {model.get_embedding_dimension()}")
    return model


# Vectorizing and  Storage
def vectorize_and_save(chunks: list[dict], collection, model: SentenceTransformer):
    total = len(chunks)

    print(f"Vectorizing {total} chunks in batches of {BATCH_SIZE}")

    for i in range(0,total,BATCH_SIZE):
        batch = chunks[i : i + BATCH_SIZE]

        texts = [c["text"] for c in batch]
        ids = [c["id"] for c in batch]
        metadata = [{
            "source": c["source"],
            "type": c["type"],
            "chunk_idx": c["chunk_idx"]
        } for c in batch]

        embeddings = model.encode(
            texts,
            normalize_embeddings=True,
            show_progress_bar=False,
            convert_to_numpy=True

        ).tolist()

        collection.upsert(
            ids=ids,
            documents=texts,
            embeddings=embeddings,
            metadatas=metadata
        )

    processed = min(i + BATCH_SIZE,total)

    print(f"  [{processed:>3}/{total}] ████{'░' * (20 - int(20 * processed/total))} {int(100 * processed/total)}%")

    print(f"ChromaDB populated with {collection.count()} vectors")


def built_vectorial_base(data_dir: str = "../data/raw"):
    print("\n📄 STEP 1: Ingest documents...")
    chunks = ingest_documents(data_dir)
 
    # Paso 2: Cargar modelo de embeddings
    print("\n🧠 STEP 2: Load model of embbedings...")
    model = load_model(EMBEDDINGS_MODEL)

    # Paso 3: Inicializar ChromaDB
    print(f"\n🗄️  STEP 3: Initializing ChromaDB in '{CHROMA_PATH}'...")
    _, collection = chroma_initializer(CHROMA_PATH, COLLECTION_NAME)
    print(f"  Collection '{COLLECTION_NAME}' list")

    print("\n⚡ STEP 4: Vectorizing and saving in ChromaDB...")
    vectorize_and_save(chunks, collection, model)

    print(f"Saved on: {CHROMA_PATH}")

    return collection,model


if __name__ == "__main__":
    built_vectorial_base("../data/raw")