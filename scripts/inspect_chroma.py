import chromadb
from pathlib import Path
import sys
import json

# Setup paths to import config
current_file = Path(__file__).resolve()
project_root = current_file.parent.parent
sys.path.append(str(project_root))

from src.data_processing.config import CHROMA_DB_DIR

def inspect_chroma():
    """
    Peeks into ChromaDB to show how documents are stored.
    """
    print(f"Connecting to ChromaDB at: {CHROMA_DB_DIR}")
    
    # Initialize client
    client = chromadb.PersistentClient(path=str(CHROMA_DB_DIR))
    
    # List collections
    collections = client.list_collections()
    if not collections:
        print("No collections found.")
        return
    
    collection_name = collections[0].name
    print(f"Inspecting collection: {collection_name}")
    
    collection = client.get_collection(name=collection_name)
    
    # Get 2 samples
    results = collection.peek(limit=2)
    
    print("\n" + "="*80)
    print("CHROMADB SAMPLE DATA PREVIEW")
    print("="*80)
    
    for i in range(len(results['ids'])):
        print(f"\n[DOCUMENT ID]: {results['ids'][i]}")
        print(f"[METADATA]: {json.dumps(results['metadatas'][i], indent=2)}")
        print(f"[CONTENT PREVIEW]:\n{results['documents'][i][:300]}...")
        print("-" * 40)

if __name__ == "__main__":
    inspect_chroma()
