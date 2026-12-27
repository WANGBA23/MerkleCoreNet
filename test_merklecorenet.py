# test_merklecorenet.py
"""
Tests for MerkleCoreNet module.
"""

import unittest
from merklecorenet import MerkleCoreNet

class TestMerkleCoreNet(unittest.TestCase):
    """Test cases for MerkleCoreNet class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = MerkleCoreNet()
        self.assertIsInstance(instance, MerkleCoreNet)
        
    def test_run_method(self):
        """Test the run method."""
        instance = MerkleCoreNet()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
