# test_viementkeccak.py
"""
Tests for ViementKeccak module.
"""

import unittest
from viementkeccak import ViementKeccak

class TestViementKeccak(unittest.TestCase):
    """Test cases for ViementKeccak class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ViementKeccak()
        self.assertIsInstance(instance, ViementKeccak)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ViementKeccak()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
