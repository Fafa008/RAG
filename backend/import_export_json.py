import json
import os
import sys
import glob
from tqdm import tqdm
import chromadb
from chromadb.config import Settings

def main():
    print("=" * 60)
    print("IMPORT DES DONNÉES CHROMADB")
    print("=" * 60)
    print()

    # Connexion ChromaDB
    client = chromadb.PersistentClient(
        path="./chroma_db",
        settings=Settings(anonymized_telemetry=False)
    )

    collection_name = "droit_malagasy_v3"
    try:
        client.delete_collection(collection_name)
    except:
        pass

    collection = client.create_collection(name=collection_name)
    print(f"✔ Collection '{collection_name}' créée")
    print()

    # Trouve tous les fichiers batch
    batch_files = sorted(glob.glob("./chroma_export/batch_*.json"))
    if not batch_files:
        print("[ERREUR] Aucun fichier batch trouvé dans ./chroma_export")
        sys.exit(1)

    print(f"[1/3] {len(batch_files)} fichiers batch trouvés")
    total_imported = 0

    # Import par batch
    for batch_file in tqdm(batch_files, desc="Import batches"):
        with open(batch_file, "r", encoding="utf-8") as f:
            data = json.load(f)
            batch_size = 5000
            ids = data["ids"]
            documents = data["documents"]
            metadatas = data["metadatas"]
            embeddings = data["embeddings"]

            for i in range(0, len(ids), batch_size):
                end = i + batch_size
                collection.add(
                    ids=ids[i:end],
                    documents=documents[i:end],
                    metadatas=metadatas[i:end],
                    embeddings=embeddings[i:end]
                )
                total_imported += min(batch_size, len(ids) - i)

    print()
    print("=" * 60)
    print(f"🎉 SUCCÈS! {total_imported} documents importés")
    print("=" * 60)

if __name__ == "__main__":
    main()