import sys
import unittest
from pathlib import Path

# Add project root to sys.path
project_root = Path(__file__).resolve().parent.parent
sys.path.append(str(project_root))

from src.retrieval.search import HybridSearchEngine

class TestHybridSearch(unittest.TestCase):
    """
    Unit tests for the HybridSearchEngine.
    """
    @classmethod
    def setUpClass(cls):
        # Initialize the engine once for all tests
        cls.engine = HybridSearchEngine()

    def test_empty_query(self):
        """Test handling of empty or whitespace queries."""
        results = self.engine.search("", limit=3)
        self.assertEqual(len(results), 0, "Empty query should return 0 results.")
        
        results = self.engine.search("   ", limit=3)
        self.assertEqual(len(results), 0, "Whitespace query should return 0 results.")

    def test_weight_balancing_alpha_1(self):
        """Test search with alpha=1.0 (Vector Only)."""
        results = self.engine.search("Quantum Intelligence", limit=3, alpha=1.0)
        self.assertGreater(len(results), 0)
        # Verify that scores are non-zero
        self.assertGreater(results[0].score, 0)

    def test_weight_balancing_alpha_0(self):
        """Test search with alpha=0.0 (Keyword Only)."""
        results = self.engine.search("Quantum", limit=3, alpha=0.0)
        self.assertGreater(len(results), 0)
        self.assertGreater(results[0].score, 0)

    def test_unknown_topic(self):
        """Test search with a completely unrelated topic."""
        # Query for something definitely not in ArXiv abstracts
        results = self.engine.search("How to bake a chocolate cake with sprinkles", limit=3)
        # Even if results are returned (due to fuzzy vector matching), 
        # the scores should be relatively low.
        # NOTE: 0.55 is a conservative threshold for unrelated text on small indices.
        if results:
            self.assertLess(results[0].score, 0.55, "Unrelated topic should have a low score.")

if __name__ == "__main__":
    unittest.main()
