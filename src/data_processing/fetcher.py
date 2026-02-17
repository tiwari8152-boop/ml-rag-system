# ============================================================================
# ArXiv Data Fetcher Module
# ============================================================================
# Purpose: Fetch technical paper abstracts from the ArXiv API
# This module:
#   1. Calls the ArXiv export API with technical search queries
#   2. Parses the XML (ATOM) response
#   3. Savess titles and abstracts as local text files
# ============================================================================

import requests
import logging
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import List, Dict, Optional
import time

# Import configuration
from .config import ARXIV_SEARCH_QUERY, MAX_ARXIV_RESULTS, RAW_DATA_DIR

# ============================================================================
# SETUP LOGGING
# ============================================================================
logger = logging.getLogger(__name__)

# ============================================================================
# ARXIV FETCHER CLASS
# ============================================================================
class ArXivFetcher:
    """
    Handles fetching and saving academic abstracts from ArXiv.
    """
    
    BASE_URL = "http://export.arxiv.org/api/query"
    
    def __init__(self, output_dir: Path = RAW_DATA_DIR):
        """
        Initialize the fetcher with an output directory.
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def fetch_abstracts(self, query: str = ARXIV_SEARCH_QUERY, max_results: int = MAX_ARXIV_RESULTS) -> List[Dict]:
        """
        Fetch abstracts from ArXiv using the search API.
        
        Args:
            query (str): The ArXiv search query
            max_results (int): Maximum number of results to retrieve
            
        Returns:
            List[Dict]: List of dictionaries containing paper data
        """
        params = {
            "search_query": query,
            "start": 0,
            "max_results": max_results,
            "sortBy": "submittedDate",
            "sortOrder": "descending"
        }
        
        logger.info(f"Fetching from ArXiv: query='{query}', max_results={max_results}...")
        
        try:
            logger.info(f"Full URL: {self.BASE_URL}?search_query={query}&max_results={max_results}")
            response = requests.get(self.BASE_URL, params=params)
            logger.info(f"ArXiv Response Status: {response.status_code}")
            response.raise_for_status()
            
            # Parse the XML response
            papers = self._parse_atom_feed(response.text)
            logger.info(f"Parsed {len(papers)} papers from ATOM feed.")
            if not papers:
                logger.warning(f"Response snippet: {response.text[:500]}")
            return papers
            
        except Exception as e:
            logger.error(f"Error fetching from ArXiv: {str(e)}")
            return []

    def _parse_atom_feed(self, xml_content: str) -> List[Dict]:
        """
        Parse the ArXiv ATOM feed to extract titles and abstracts.
        """
        papers = []
        # ArXiv uses namespaces in their XML
        namespaces = {'atom': 'http://www.w3.org/2005/Atom'}
        
        try:
            root = ET.fromstring(xml_content)
            
            # Find all <entry> tags
            for entry in root.findall('atom:entry', namespaces):
                title = entry.find('atom:title', namespaces).text.strip().replace('\n', ' ')
                summary = entry.find('atom:summary', namespaces).text.strip()
                published = entry.find('atom:published', namespaces).text
                
                # Create a clean filename from the title
                clean_title = "".join([c if c.isalnum() or c in (' ', '_') else '' for c in title]).replace(' ', '_')
                filename = f"{clean_title[:50]}.txt"
                
                papers.append({
                    "title": title,
                    "summary": summary,
                    "published": published,
                    "filename": filename
                })
                
            return papers
            
        except Exception as e:
            logger.error(f"Error parsing ArXiv ATOM feed: {str(e)}")
            return []

    def save_papers(self, papers: List[Dict]):
        """
        Save the fetched papers as text files in the output directory.
        """
        logger.info(f"Saving {len(papers)} papers to {self.output_dir}...")
        
        saved_count = 0
        for paper in papers:
            file_path = self.output_dir / paper['filename']
            
            try:
                content = f"TITLE: {paper['title']}\nPUBLISHED: {paper['published']}\n\nABSTRACT:\n{paper['summary']}"
                
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(content)
                saved_count += 1
                
            except Exception as e:
                logger.warning(f"Failed to save paper '{paper['title']}': {str(e)}")
                
        logger.info(f"Successfully saved {saved_count} papers.")

# ============================================================================
# MAIN TESTING
# ============================================================================
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    fetcher = ArXivFetcher()
    results = fetcher.fetch_abstracts(max_results=5)
    fetcher.save_papers(results)
