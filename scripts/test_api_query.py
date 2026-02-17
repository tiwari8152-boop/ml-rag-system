import requests
import json

def test_query(query: str):
    url = "http://localhost:8000/query"
    payload = {
        "query": query,
        "top_k": 3
    }
    
    print(f"\nSending Query: {query}")
    print("-" * 50)
    
    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        result = response.json()
        
        print(f"ANSWER:\n{result['answer']}")
        print("\nSOURCES:")
        for src in result['sources']:
            filename = src['metadata'].get('filename', 'Unknown')
            # score = src.get('score', 0)
            print(f"- {filename}")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    # Test with a specific topic from our ArXiv data
    test_query("What is the proposed framework for Algebraic Quantum Intelligence?")
