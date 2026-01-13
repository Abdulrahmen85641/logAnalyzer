from src.models import log_stream
from src.analyzer import LogAnalyzer

def main():
    print("Initializing High-Performance Log System...\n")

    # Using the Context Manager (with statement)
    # This ensures resources are managed automatically.
    with LogAnalyzer(log_stream(5000)) as analyzer:
        
        # 1. Test Length (__len__)
        print(f"Total Logs: {len(analyzer)}")

        # 2. Test Filtering (__call__)
        errors = analyzer("ERROR")
        print(f"Error Count: {len(errors)}")

        # 3. Test Indexing (__getitem__)
        if len(errors) > 0:
            print(f"First Error Detail: {errors[0]}")

    print("\nProgram finished successfully.")

if __name__ == "__main__":
    main()