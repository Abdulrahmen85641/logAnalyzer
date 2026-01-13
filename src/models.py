import random
from datetime import datetime
from typing import Generator, List

class LogEntry:
    """
    Represents a single log record.
    
    OPTIMIZATION:
    Uses __slots__ to suppress the creation of __dict__ for each instance.
    This reduces memory usage per object by ~60% in large-scale applications.
    """
    __slots__ = ['time', 'level', 'msg']

    def __init__(self, time: str, level: str, msg: str):
        self.time = time
        self.level = level
        self.msg = msg

    def __repr__(self) -> str:
        return f"[{self.time}] {self.level}: {self.msg}"

def log_stream(n: int = 1000) -> Generator[LogEntry, None, None]:
    """
    Simulates a stream of server logs using Lazy Evaluation.
    
    Args:
        n (int): Number of logs to generate.
        
    Yields:
        LogEntry: One log object at a time (Memory Efficient).
    """
    levels = ["INFO", "WARNING", "ERROR", "DEBUG"]
    
    for i in range(n):
        t = datetime.now().strftime("%H:%M:%S")
        l = random.choice(levels)
        m = f"System message #{i}"
        
        # Yield passes control back to the caller immediately
        # preventing the need to load all 'n' items into RAM at once.
        yield LogEntry(t, l, m)