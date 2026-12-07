# test_corelib.py
"""
Tests for core-lib module.
"""

import unittest
from corelib import core-lib

class Testcore-lib(unittest.TestCase):
    """Test cases for core-lib class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = core-lib()
        self.assertIsInstance(instance, core-lib)
        
    def test_run_method(self):
        """Test the run method."""
        instance = core-lib()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
