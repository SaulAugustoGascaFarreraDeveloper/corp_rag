import json
import csv
from pathlib import Path

CHUNK_SIZE = 400

CHUNK_OVERLAP = 60

def chunk_text(text:str,chunk_size: int = CHUNK_SIZE,overlap: int  = CHUNK_OVERLAP) -> list[str]:
    words = text.split()

    if len(words) <= chunk_size:
        return [text.strip()]
    
    chunks = []
    step = chunk_size - overlap

    for i in range(0,len(words),step):
        chunk = " ".join(words[i : i + chunk_size])
        chunks.append(chunk)

        if i + chunk_size >= len(words):
            break


    return chunks


def load_markdown(filepath: Path) -> str:
    return filepath.read_text(encoding="utf-8")


LOADERS = {
    ".md": load_markdown,
    #".json": ".json",
    #".csv": '.csv'
}

def ingest_documents(data_dir: str) -> list[dict]:
    all_chunks = []
    data_path = Path(data_dir)

    files = list(data_path.rglob("*.*"))
    supported_files = [f for f in files if f.suffix in LOADERS]

    for filepath in supported_files:
        extension = filepath.suffix
        type = filepath.parent.name

        loader = LOADERS[extension]
        full_text = loader(filepath)

        #split in chunks
        chunks = chunk_text(full_text)

        for idx,chunk in enumerate(chunks):
            chunk_id = f"{filepath.stem}_chunk_{idx}"
            all_chunks.append({
                "id":        chunk_id,
                "text":     chunk,
                "source":    filepath.name,
                "type":      type,
                "chunk_idx": idx
            })

        print(f"  ✓ {filepath.name:<45} → {len(chunks)} chunks")


    print(f"\n📊 Total chunks generated: {len(all_chunks)}")
    return all_chunks


if __name__ == "__main__":

    chunks = ingest_documents("../data/raw")

    if chunks:
        print("---Chunk Sample---")
        c = chunks[0]

        print(f"Source: {c['source']}")
        print(f"Type: {c['type']}")
        print(f"ID: {c['id']}")
        print(f"Text  : {c['text'][:200]}...")

        