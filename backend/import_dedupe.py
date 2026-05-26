import json
import os
import glob
from collections import defaultdict

os.environ["ANONYMIZED_TELEMETRY"] = "False"
os.environ["CHROMA_TELEMETRY"] = "False"

import chromadb
from chromadb.config import Settings
from tqdm import tqdm

PROGRESS_FILE = "./import_progress.txt"

def get_completed():
    if os.path.exists(PROGRESS_FILE):
        with open(PROGRESS_FILE, "r") as f:
            return set(line.strip() for line in f if line.strip())
    return set()

def mark_done(name):
    with open(PROGRESS_FILE, "a") as f:
        f.write(name + "\n")

print("=" * 60)
print("IMPORT CHROMADB (avec déduplication)")
print("=" * 60)

batch_files = sorted(glob.glob("./chroma_export/batch_*.json"))
if not batch_files:
    batch_files = sorted(glob.glob("./chroma_export/*/batch_*.json"))

completed = get_completed()
remaining = [f for f in batch_files if os.path.basename(f) not in completed]

print(f"Batches: {len(batch_files)} | Faits: {len(completed)} | Restants: {len(remaining)}")

client = chromadb.PersistentClient(path="./chroma_db", settings=Settings(anonymized_telemetry=False))
collection = client.get_or_create_collection(name="droit_malagasy_v3")
print(f"Collection: {collection.count()} docs existants")

# Garde trace des IDs déjà ajoutés
all_existing_ids = set()
try:
    existing = collection.get(limit=1000000, include=[])
    all_existing_ids = set(existing["ids"])
except:
    pass

print(f"IDs existants: {len(all_existing_ids)}")

for batch_file in tqdm(remaining, desc="Import"):
    batch_name = os.path.basename(batch_file)
    
    with open(batch_file, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    if not data.get("ids"):
        mark_done(batch_name)
        continue
    
    # Déduplique les IDs dans ce batch
    unique_data = {"ids": [], "documents": [], "metadatas": [], "embeddings": []}
    seen = set()
    
    for i, doc_id in enumerate(data["ids"]):
        # Ignore si déjà dans la base OU déjà vu dans ce batch
        if doc_id not in all_existing_ids and doc_id not in seen:
            unique_data["ids"].append(doc_id)
            unique_data["documents"].append(data["documents"][i])
            meta = data["metadatas"][i] or {}
            unique_data["metadatas"].append({k: ("" if v is None else v) for k, v in meta.items()})
            unique_data["embeddings"].append(data["embeddings"][i])
            seen.add(doc_id)
            all_existing_ids.add(doc_id)
    
    if not unique_data["ids"]:
        mark_done(batch_name)
        continue
    
    # Import par lots de 1000 (plus petit pour éviter les erreurs)
    for i in range(0, len(unique_data["ids"]), 1000):
        end = min(i + 1000, len(unique_data["ids"]))
        try:
            collection.add(
                ids=unique_data["ids"][i:end],
                documents=unique_data["documents"][i:end],
                metadatas=unique_data["metadatas"][i:end],
                embeddings=unique_data["embeddings"][i:end]
            )
        except Exception as e:
            print(f"\nErreur batch {batch_name} position {i}: {e}")
            continue
    
    mark_done(batch_name)

print(f"\n✅ SUCCÈS! {collection.count()} documents uniques")
if os.path.exists(PROGRESS_FILE): os.remove(PROGRESS_FILE)