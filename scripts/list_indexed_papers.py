import chromadb
from pathlib import Path
import sys

# Setup paths
sys.path.append('.')
from src.data_processing.config import CHROMA_DB_DIR

def list_papers():
    client = chromadb.PersistentClient(path=str(CHROMA_DB_DIR))
    collections = client.list_collections()
    if not collections:
        print("No collections.")
        return
    
    collection = client.get_collection(name=collections[0].name)
    results = collection.get(include=['metadatas'])
    
    titles = set()
    print("DEBUG: First metadata item keys:", results['metadatas'][0].keys())
    for meta in results['metadatas']:
        # Try different potential keys
        title = meta.get('filename') or meta.get('title') or meta.get('source') or 'Unknown'
        titles.add(title)
    
    print("\n--- INDEXED PAPERS ---")
    for title in sorted(list(titles))[:20]: # Limit to 20
        print(f"- {title}")

if __name__ == "__main__":
    list_papers()
