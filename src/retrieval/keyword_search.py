# ============================================================================
# KEYWORD SEARCH MODULE
# ============================================================================
# Purpose: Provide exact-match keyword searching to complement vector search.
#          Uses a simple token-frequency approach to rank documents.
# ============================================================================

import re
import math
from typing import List, Dict, Set
from collections import Counter

class KeywordSearchEngine:
    """
    A lightweight keyword search engine for technical terms.
    """
    def __init__(self):
        # 1. Initialize a simple cache for document tokens
        self.doc_tokens = {}
        # 2. Store the total number of documents
        self.num_docs = 0

    def tokenize(self, text: str) -> List[str]:
        """
        Convert text into a list of lowercase technical tokens.
        """
        # 3. Use regex to find words (handling underscores and dots in tech terms)
        return re.findall(r'[a-zA-Z0-9._-]+', text.lower())

    def search(self, query: str, documents: List[Dict], limit: int = 5) -> List[Dict]:
        """
        Rank documents by how many query tokens they contain.
        
        Args:
            query (str): The user's technical question.
            documents (List[Dict]): Chunks retrieved from a broad search or database.
            
        Returns:
            List[Dict]: Ranked documents with a 'keyword_score'.
        """
        query_tokens = set(self.tokenize(query))
        if not query_tokens:
            return documents[:limit]

        results = []
        for doc in documents:
            doc_text = doc.get('text', '').lower()
            # 4. Count overlapping tokens
            matches = sum(1 for token in query_tokens if token in doc_text)
            
            # 5. Calculate a simple frequency score
            score = matches / len(query_tokens) if query_tokens else 0
            
            # 6. Store the score in a copy of the document
            scored_doc = doc.copy()
            scored_doc['keyword_score'] = score
            results.append(scored_doc)

        # 7. Sort by score descending
        results.sort(key=lambda x: x['keyword_score'], reverse=True)
        return results[:limit]

# ============================================================================
# Interview Tip for Hybrid Search:
# "While Vector Search is great for 'meaning', it often misses exact technical 
# acronyms (like 'AQI' or 'GTS'). I implemented a Hybrid Search layer that 
# combines semantic distance with a Keyword frequency score. This ensures 
# that the system is both 'smart' (understanding context) and 'precise' 
# (matching specific technical identifiers)."
# ============================================================================
