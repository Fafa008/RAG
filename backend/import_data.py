import json
import gzip
import os
import sys

# Désactive la télémétrie
os.environ["ANONYMIZED_TELEMETRY"] = "False"
os.environ["CHROMA_TELEMETRY"] = "False"

import chromadb
from chromadb.config import Settings
from tqdm import tqdm

def main():
    print("=" * 60)
    print("IMPORT DES DONNÉES CHROMADB")
    print("=" * 60)
    print()
    
    # Charge le fichier GZ
    gz_file = "chroma_export.json.gz"
    
    if not os.path.exists(gz_file):
        print(f"[ERREUR] Fichier {gz_file} non trouvé!")
        sys.exit(1)
    
    print(f"[1/4] Chargement de {gz_file}...")
    print("      (Cela peut prendre quelques minutes pour un gros fichier)")
    
    with gzip.open(gz_file, "rt", encoding="utf-8") as f:
        data = json.load(f)
    
    total = len(data["ids"])
    print(f"      ✓ {total} documents chargés")
    print()
    
    # Connexion à ChromaDB
    print("[2/4] Connexion à ChromaDB...")
    client = chromadb.PersistentClient(
        path="./chroma_db",
        settings=Settings(anonymized_telemetry=False)
    )
    
    # Crée la collection
    collection_name = "droit_malagasy_v3"
    
    # Supprime si existe
    try:
        client.delete_collection(collection_name)
    except:
        pass
    
    collection = client.create_collection(name=collection_name)
    print(f"      ✓ Collection '{collection_name}' créée")
    print()
    
    # Import par lots
    print("[3/4] Import des données...")
    batch_size = 1000
    
    for i in tqdm(range(0, total, batch_size), desc="      Import"):
        end = min(i + batch_size, total)
        
        # Prépare le batch
        batch_ids = data["ids"][i:end]
        batch_docs = data["documents"][i:end]
        batch_meta = data["metadatas"][i:end]
        batch_emb = data["embeddings"][i:end]
        
        # Nettoie les métadonnées (remplace None par "")
        clean_meta = []
        for m in batch_meta:
            if m is None:
                clean_meta.append({})
            else:
                clean_meta.append({k: (v if v is not None else "") for k, v in m.items()})
        
        # Ajoute à la collection
        collection.add(
            ids=batch_ids,
            documents=batch_docs,
            metadatas=clean_meta,
            embeddings=batch_emb
        )
    
    print()
    
    # Vérification
    print("[4/4] Vérification...")
    final_count = collection.count()
    print(f"      ✓ {final_count} documents dans la base")
    print()
    
    if final_count == total:
        print("=" * 60)
        print("✅ IMPORT RÉUSSI!")
        print("=" * 60)
        print()
        print("Vous pouvez maintenant lancer le serveur:")
        print("  uvicorn app.main:app --reload")
        print()
    else:
        print(f"[ATTENTION] Attendu {total}, obtenu {final_count}")


if __name__ == "__main__":
    main()