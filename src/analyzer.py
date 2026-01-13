from typing import List, Any, Optional
from .models import LogEntry

class LogAnalyzer:
    """
    A container for analyzing log data streams.
    Implements Pythonic dunder methods for list-like behavior.
    """

    def __init__(self, source_generator):
        # In a real scenario, we might process this in chunks.
        # Here we consume the generator into a list for indexed access.
        self._logs: List[LogEntry] = list(source_generator)
        print(f"--> [System] Loaded {len(self._logs)} logs into memory.")

    def __getitem__(self, index: int) -> LogEntry:
        """Allows access via bracket notation: analyzer[0]"""
        return self._logs[index]

    def __call__(self, level_filter: str) -> List[LogEntry]:
        """
        Allows the object to be called like a function to filter data.
        Usage: analyzer("ERROR")
        """
        return [log for log in self._logs if log.level == level_filter]

    def __len__(self) -> int:
        """Returns the total count of logs."""
        return len(self._logs)

    def __iter__(self):
        """Allows looping: for log in analyzer:"""
        return iter(self._logs)

    # --- Context Manager Implementation (The 'with' statement) ---
    
    def __enter__(self):
        """Setup logic when entering a 'with' block."""
        print("--> [Session] Starting analysis session...")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """
        Cleanup logic when exiting a 'with' block.
        Handles errors gracefully so the program doesn't crash unexpectedly.
        """
        print("--> [Session] Closing resources.")
        
        if exc_type:
            print(f"--> [Alert] An error occurred: {exc_val}")
            # Return True to suppress the error, False to let it crash.
            # We return False to let the user know something went wrong.
            return False 
        
        print("--> [Session] clean exit.")
        return True