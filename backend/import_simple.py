import json
import os
import glob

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
print("IMPORT CHROMADB")
print("=" * 60)

batch_files = sorted(glob.glob("./chroma_export/batch_*.json"))
if not batch_files:
    batch_files = sorted(glob.glob("./chroma_export/*/batch_*.json"))

completed = get_completed()
remaining = [f for f in batch_files if os.path.basename(f) not in completed]

print(f"Batches: {len(batch_files)} | Faits: {len(completed)} | Restants: {len(remaining)}")

client = chromadb.PersistentClient(path="./chroma_db", settings=Settings(anonymized_telemetry=False))
collection = client.get_or_create_collection(name="droit_malagasy_v3")
print(f"Collection: {collection.count()} docs")

for batch_file in tqdm(remaining, desc="Import"):
    batch_name = os.path.basename(batch_file)
    with open(batch_file, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    if not data.get("ids"):
        mark_done(batch_name)
        continue
    
    clean_meta = [{k: ("" if v is None else v) for k, v in (m or {}).items()} for m in data.get("metadatas", [])]
    
    for i in range(0, len(data["ids"]), 2000):
        end = min(i + 2000, len(data["ids"]))
        collection.add(ids=data["ids"][i:end], documents=data["documents"][i:end], metadatas=clean_meta[i:end], embeddings=data["embeddings"][i:end])
    
    mark_done(batch_name)

print(f"\n✅ SUCCÈS! {collection.count()} documents")
if os.path.exists(PROGRESS_FILE): os.remove(PROGRESS_FILE)