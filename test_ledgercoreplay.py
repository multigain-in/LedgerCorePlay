# test_ledgercoreplay.py
"""
Tests for LedgerCorePlay module.
"""

import unittest
from ledgercoreplay import LedgerCorePlay

class TestLedgerCorePlay(unittest.TestCase):
    """Test cases for LedgerCorePlay class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = LedgerCorePlay()
        self.assertIsInstance(instance, LedgerCorePlay)
        
    def test_run_method(self):
        """Test the run method."""
        instance = LedgerCorePlay()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
