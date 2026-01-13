# Memory Efficient Log Analyzer

A high-performance Python tool designed to process and analyze server log streams using advanced memory management techniques.

## 🚀 Key Features

### 1. Memory Optimization (`__slots__`)
The `LogEntry` class utilizes `__slots__` to explicitly declare data attributes. This prevents the creation of the dynamic `__dict__` for every object, reducing memory overhead by approximately **40-60%** for large datasets.

### 2. Lazy Evaluation (Generators)
Data is ingested via a generator pipeline (`yield`). This allows the system to process infinite streams of data without requiring the entire dataset to be loaded into RAM strictly at initialization.

### 3. Pythonic Interface (Dunder Methods)
The analyzer implements custom behavior to act as a native Python type:
- `__getitem__`: Indexable access (`analyzer[0]`).
- `__call__`: Functor capability for filtering (`analyzer("ERROR")`).
- `__enter__ / __exit__`: Context management support for safe resource handling.

## 🛠️ Usage

```python
from src.models import log_stream
from src.analyzer import LogAnalyzer

# Generate 10,000 logs and analyze safely
with LogAnalyzer(log_stream(10000)) as analyzer:
    # Filter for errors
    errors = analyzer("ERROR")
    print(f"Found {len(errors)} errors")