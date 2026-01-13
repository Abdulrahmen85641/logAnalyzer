import unittest
from src.models import LogEntry, log_stream
from src.analyzer import LogAnalyzer

class TestLogAnalyzer(unittest.TestCase):

    def setUp(self):
        """
        Runs BEFORE every test.
        Creates a small batch of logs for testing.
        """
        self.test_data = [
            LogEntry("10:00:00", "INFO", "Test Msg 1"),
            LogEntry("10:00:01", "ERROR", "Test Msg 2"),
            LogEntry("10:00:02", "WARNING", "Test Msg 3"),
            LogEntry("10:00:03", "ERROR", "Test Msg 4"),
        ]
        # We manually inject the list into the analyzer to isolate the test
        # (Mocking the generator)
        self.analyzer = LogAnalyzer(self.test_data)

    def test_slots_memory_optimization(self):
        """Test 1: Verify that __slots__ is actually working."""
        log = self.analyzer[0]
        
        # Verify 'level' exists
        self.assertEqual(log.level, "INFO")
        
        # Verify we CANNOT add new attributes (proving slots is active)
        with self.assertRaises(AttributeError):
            log.new_fake_attr = "This should fail"  # type: ignore

    def test_indexing_getitem(self):
        """Test 2: Verify analyzer[index] works."""
        self.assertEqual(self.analyzer[0].msg, "Test Msg 1")
        self.assertEqual(self.analyzer[3].msg, "Test Msg 4")

    def test_filtering_call(self):
        """Test 3: Verify analyzer('ERROR') filtering works."""
        errors = self.analyzer("ERROR")
        
        # Should find exactly 2 errors from our setup data
        self.assertEqual(len(errors), 2)
        self.assertEqual(errors[0].level, "ERROR")
        self.assertEqual(errors[1].level, "ERROR")

    def test_length_len(self):
        """Test 4: Verify len(analyzer) works."""
        self.assertEqual(len(self.analyzer), 4)

    def test_context_manager(self):
        """Test 5: Verify 'with' statement works without crashing."""
        try:
            with LogAnalyzer(self.test_data) as az:
                self.assertEqual(len(az), 4)
        except Exception as e:
            self.fail(f"Context manager raised an exception: {e}")

if __name__ == '__main__':
    unittest.main()